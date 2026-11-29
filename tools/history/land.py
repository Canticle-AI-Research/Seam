"""Land pending HISTORY entries: number them after main and rebuild derived state.

Operator rule (2026-11-26, HISTORY#709). Run as the last step before pushing a
pull request:

    git fetch origin
    python -m tools.history.land --agent claude-opus-5-5

Under the history lock shared by every worktree it:
1. unlands this branch's own tail -- numbered entries beyond the history of
   ``merge-base(HEAD, origin/main)`` -- back into pending files (content and
   timing preserved) and restores the derived history files from that
   merge-base, so landing can be repeated after review fixes and a branch that
   lost a numbering race can recover;
2. refuses, keeping every pending entry, until HEAD contains ``origin/main``
   (update the branch, then re-run);
3. numbers every pending entry after main's latest in completion order (an
   entry always lands after the entry it supersedes), with ``date`` = landing
   time plus the recorded ``observed_at``/``completed_at``;
4. resolves ``pending:<key>`` supersedes and ``HISTORY#pending:<key>``
   references (in entry bodies and tracked Markdown, never in HISTORY.md's
   existing bytes), prepared entirely in memory and rolled back on any error;
5. removes the pending files and runs the closeout chain
   (``tools.history.closeout --resume-entry``) while still holding the lock.

Seam allows one active PR, so the number reflects merge order. Main stays
append-only; only a branch's never-merged tail is ever unlanded.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import re
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

from tools.history.history_lib import (
    REPO_ROOT,
    Entry,
    estimate_tokens,
    format_entry,
    parse_entries,
)
from tools.history.new_entry import history_lock
from tools.history.pending import (
    PENDING_DIRNAME,
    PendingEntry,
    PendingError,
    list_pending,
    new_key,
    pending_dir,
    write_pending,
)
from tools.history.rebuild_index import rebuild

DERIVED_FILES = (
    "HISTORY.md",
    "HISTORY_INDEX.md",
    ".seam/streams/history/index.md",
    ".seam/streams/history/log.md",
    ".seam/cross_index.md",
)
ARCHIVE_DIR = ".seam/cross_index_archive"
PENDING_REF = re.compile(rb"#pending:(\d{8}T\d{6}Z-[a-z0-9][a-z0-9-]*-[0-9a-f]{8})")


class LandError(RuntimeError):
    """Landing refused or failed; HISTORY.md is unchanged unless stated."""


def _git(repo_root: Path, *args: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(["git", *args], cwd=repo_root, capture_output=True)


def base_history(repo_root: Path, base_ref: str) -> bytes:
    result = _git(repo_root, "show", f"{base_ref}:HISTORY.md")
    if result.returncode != 0:
        raise LandError(f"cannot read HISTORY.md at {base_ref}; fetch it first")
    return result.stdout


def _now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _header_field(entry: Entry, name: str) -> str | None:
    text = entry.raw.decode("utf-8", errors="replace")
    header = text.split("\n---\n", 1)[0]
    for line in header.splitlines():
        key, _, value = line.partition(":")
        if key.strip() == name:
            return value.strip() or None
    return None


def _restore_derived(repo_root: Path, rev: str) -> None:
    present = _git(repo_root, "ls-tree", "--name-only", rev, "--", *DERIVED_FILES)
    paths = [p for p in present.stdout.decode().splitlines() if p]
    if paths and _git(repo_root, "checkout", rev, "--", *paths).returncode != 0:
        raise LandError(f"could not restore derived history files from {rev}")
    archive = repo_root / ARCHIVE_DIR
    if archive.is_dir():
        for path in archive.glob("*"):
            if path.is_file():
                path.unlink()
    listed = _git(repo_root, "ls-tree", "--name-only", rev, "--", f"{ARCHIVE_DIR}/")
    if listed.stdout.strip():
        if _git(repo_root, "checkout", rev, "--", ARCHIVE_DIR).returncode != 0:
            raise LandError(f"could not restore {ARCHIVE_DIR} from {rev}")


def _utc_stamp(value: str, where: str) -> str:
    try:
        parsed = _dt.datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError as exc:
        raise LandError(f"{where}: date {value!r} is not ISO 8601") from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=_dt.timezone.utc)
    return parsed.astimezone(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _parse(data: bytes, where: str) -> list[Entry]:
    try:
        return parse_entries(data) if data else []
    except ValueError as exc:
        raise LandError(
            f"{where} does not parse: {exc}. If main was merged before landing, abort "
            "that merge (git merge --abort, or reset to the pre-merge commit), run land to "
            "unland this branch's entries, commit, then merge main and land again"
        ) from exc


TAIL_REF = re.compile(rb"HISTORY#(\d+)(?![\w])(?:-(#?)(\d+)(?![\w]))?")
RELANDED_KEY = re.compile(r"^\d{8}T\d{6}Z-relanded-(\d+)-")
SUPERSEDES_LINE = re.compile(rb"(?m)^supersedes: (#?0*(\d+))\r?$")
BARE_REF = "(?<![#\\w-])#0*{id}(?!\\d)"


def _unresolve_bytes(data: bytes, keys: dict[int, str]) -> bytes:
    """Map ``HISTORY#<tail id>`` back to ``HISTORY#pending:<key>`` (re-landing)."""

    def one(raw: bytes) -> bytes:
        entry_id = int(raw)
        return f"#pending:{keys[entry_id]}".encode() if entry_id in keys else b"#" + raw

    def replace(match: re.Match[bytes]) -> bytes:
        text = b"HISTORY" + one(match.group(1))
        if match.group(3) is not None:
            end = one(match.group(3))
            text += b"-" + (end if match.group(2) or end.startswith(b"#pending:") else end[1:])
        return text

    return TAIL_REF.sub(replace, data)


def _snapshot_derived(repo_root: Path) -> dict[Path, bytes]:
    saved: dict[Path, bytes] = {}
    for name in DERIVED_FILES:
        path = repo_root / name
        if path.is_file():
            saved[path] = path.read_bytes()
    archive = repo_root / ARCHIVE_DIR
    if archive.is_dir():
        for path in archive.glob("*"):
            if path.is_file():
                saved[path] = path.read_bytes()
    return saved


def _restore_snapshot(repo_root: Path, saved: dict[Path, bytes]) -> None:
    archive = repo_root / ARCHIVE_DIR
    if archive.is_dir():
        for path in archive.glob("*"):
            if path.is_file() and path not in saved:
                path.unlink()
    for name in DERIVED_FILES:
        path = repo_root / name
        if path.is_file() and path not in saved:
            path.unlink()
    for path, data in saved.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def _unland(repo_root: Path, old_base: str) -> tuple[list[Path], dict[int, str]]:
    """Turn numbered entries beyond ``old_base``'s history back into pending files.

    All-or-nothing: every tail entry is validated and keyed first; references
    to tail ids in tail bodies and tracked Markdown become pending references
    so re-landing renumbers them consistently; any failure removes the files
    written so far and restores the documents.
    """
    history_path = repo_root / "HISTORY.md"
    base = base_history(repo_root, old_base)
    current = history_path.read_bytes() if history_path.exists() else b""
    if current == base:
        return [], {}
    if not current.startswith(base):
        raise LandError(
            f"HISTORY.md is not an append-only extension of {old_base}; resolve it by hand"
        )
    base_count = len(_parse(base, f"HISTORY.md at {old_base}"))
    tail = _parse(current, "HISTORY.md")[base_count:]
    plans: list[tuple[Entry, str, str]] = []
    for entry in tail:
        completed = _header_field(entry, "completed_at") or _utc_stamp(
            entry.date, f"entry #{entry.id:03d}"
        )
        try:
            key = new_key(f"relanded-{entry.id}", completed)
        except PendingError as exc:
            raise LandError(f"entry #{entry.id:03d} cannot be unlanded: {exc}") from exc
        plans.append((entry, completed, key))
    keys = {entry.id: key for entry, _completed, key in plans}
    doc_updates: dict[Path, tuple[bytes, bytes]] = {}
    for path in _reference_files(repo_root):
        original = path.read_bytes()
        updated = _unresolve_bytes(original, keys)
        if updated != original:
            doc_updates[path] = (original, updated)
    pending_updates: dict[Path, tuple[bytes, bytes]] = {}
    for existing in sorted(pending_dir(repo_root).glob("*.md")) if pending_dir(repo_root).is_dir() else []:
        original = existing.read_bytes()
        updated = _unresolve_bytes(original, keys)
        match = SUPERSEDES_LINE.search(updated)
        if match and int(match.group(2)) in keys:
            updated = (updated[: match.start(1)] + f"pending:{keys[int(match.group(2))]}".encode()
                       + updated[match.end(1):])
        if updated != original:
            pending_updates[existing] = (original, updated)
    saved = _snapshot_derived(repo_root)
    written: list[Path] = []
    try:
        for entry, completed, key in plans:
            supersedes = entry.supersedes
            if supersedes != "none":
                target = int(supersedes.lstrip("#"))
                supersedes = f"pending:{keys[target]}" if target in keys else str(target)
            body = _unresolve_bytes(entry.body.encode("utf-8"), keys).decode("utf-8")
            refs = _unresolve_bytes(entry.refs.encode("utf-8"), keys).decode("utf-8")
            written.append(write_pending(
                repo_root,
                agent=entry.agent,
                status=entry.status,
                topics=entry.topics,
                commits=entry.commits,
                refs=refs,
                supersedes=supersedes,
                body=body,
                slug=f"relanded-{entry.id}",
                observed_at=_header_field(entry, "observed_at"),
                completed_at=completed,
                key=key,
            ))
        for path, (_original, updated) in doc_updates.items():
            path.write_bytes(updated)
        for path, (_original, updated) in pending_updates.items():
            path.write_bytes(updated)
        _restore_derived(repo_root, old_base)
    except Exception as exc:
        for path in written:
            path.unlink(missing_ok=True)
        for path, (original, _updated) in doc_updates.items():
            path.write_bytes(original)
        for path, (original, _updated) in pending_updates.items():
            path.write_bytes(original)
        _restore_snapshot(repo_root, saved)
        raise LandError(f"could not unland the branch tail (no change kept): {exc}") from exc
    return written, keys


def unland_tail(repo_root: Path, old_base: str) -> list[Path]:
    """Unland this branch's tail beyond ``old_base``; returns the pending files."""
    return _unland(repo_root, old_base)[0]


def _ordered(pending: list[PendingEntry]) -> list[PendingEntry]:
    """Completion order, adjusted so an entry lands after the one it supersedes."""
    keys = {entry.key for entry in pending}
    remaining = list(pending)
    placed: list[PendingEntry] = []
    done: set[str] = set()
    while remaining:
        for index, entry in enumerate(remaining):
            target = entry.supersedes.split(":", 1)[1] if entry.supersedes.startswith("pending:") else None
            if target is not None and target not in keys:
                raise LandError(f"{entry.key} supersedes unknown pending entry {target}")
            if target is None or target in done:
                placed.append(remaining.pop(index))
                done.add(entry.key)
                break
        else:
            raise LandError("pending supersedes references form a cycle")
    return placed


def _resolve_bytes(data: bytes, mapping: dict[str, int], where: str) -> bytes:
    """Replace ``#pending:<known key>`` with ``#NNN``; refuse any other real key."""
    if mapping:
        known = re.compile(
            b"#pending:(" + b"|".join(re.escape(k.encode()) for k in mapping) + b")(?![0-9a-f])"
        )
        data = known.sub(lambda m: f"#{mapping[m.group(1).decode()]:03d}".encode(), data)
    leftover = PENDING_REF.search(data)
    if leftover:
        raise LandError(f"{where} references unknown pending entry {leftover.group(1).decode()}")
    return data


def _reference_files(repo_root: Path) -> list[Path]:
    listed = _git(repo_root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    skip = {"HISTORY.md", "HISTORY_INDEX.md"}
    files = []
    for raw in listed.stdout.split(b"\0"):
        name = raw.decode("utf-8", errors="replace")
        if not name.endswith(".md") or name in skip or name.startswith(".seam/"):
            continue
        path = repo_root / name
        if path.is_file():
            files.append(path)
    return files


def _renumber_report(
    repo_root: Path, relanded: dict[int, str], mapping: dict[str, int], history: bytes
) -> list[str]:
    """Old->new numbers for re-landed entries, plus bare ``#<old>`` left for review.

    ``HISTORY#NNN``, ``HISTORY#NNN-#MMM`` and ``refs`` are renumbered
    automatically. A bare ``#NNN`` is not: it may be a PR or issue number.
    """
    lines: list[str] = []
    landed = {entry.id: entry for entry in _parse(history, "landed HISTORY.md")}
    for old_id, key in sorted(relanded.items()):
        new_id = mapping.get(key)
        if new_id is None or new_id == old_id:
            continue
        lines.append(f"re-landed #{old_id:03d} as #{new_id:03d}")
        pattern = re.compile(BARE_REF.format(id=old_id).encode())
        places = [f"entry #{e.id:03d}" for i, e in landed.items() if i in mapping.values()
                  and pattern.search(e.body.encode("utf-8"))]
        places += [str(path.relative_to(repo_root)) for path in _reference_files(repo_root)
                   if pattern.search(path.read_bytes())]
        if places:
            lines.append(f"  review bare #{old_id:03d} (may mean the old entry) in: {', '.join(places)}")
    return lines


def _default_derived(agent: str) -> Callable[[Path, int], None]:
    def run(repo_root: Path, last_id: int) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "tools.history.closeout", "--agent", agent,
             "--resume-entry", str(last_id)],
            cwd=repo_root,
        )
        if result.returncode != 0:
            raise LandError(
                f"entries landed through #{last_id:03d} but the closeout chain failed; "
                f"fix it and run: python -m tools.history.closeout --agent {agent} "
                f"--resume-entry {last_id}"
            )

    return run


def land_pending(
    repo_root: Path,
    *,
    base_ref: str = "origin/main",
    now: str | None = None,
    derived: Callable[[Path, int], None] | None = None,
    agent: str = "history-land",
    report: list[str] | None = None,
) -> list[int]:
    """Number every pending entry after main; returns the assigned ids."""
    repo_root = Path(repo_root)
    history_path = repo_root / "HISTORY.md"
    with history_lock(repo_root):
        merge_base = _git(repo_root, "merge-base", "HEAD", base_ref)
        if merge_base.returncode != 0:
            raise LandError(f"cannot find a merge-base with {base_ref}; fetch it first")
        _written, relanded = _unland(repo_root, merge_base.stdout.decode().strip())
        if _git(repo_root, "merge-base", "--is-ancestor", base_ref, "HEAD").returncode != 0:
            raise LandError(
                f"HEAD does not contain {base_ref}; pending entries are kept. "
                "Update the branch from it, then re-run land"
            )
        base = base_history(repo_root, base_ref)
        current = history_path.read_bytes() if history_path.exists() else b""
        if current != base:
            raise LandError(f"HISTORY.md differs from {base_ref} after unlanding; resolve it by hand")
        try:
            pending = _ordered(list_pending(repo_root))
        except PendingError as exc:
            raise LandError(f"invalid pending entry: {exc}") from exc
        if not pending:
            raise LandError("no pending history entries to land")

        entries = _parse(current, "HISTORY.md")
        next_id = (entries[-1].id + 1) if entries else 1
        mapping = {entry.key: next_id + offset for offset, entry in enumerate(pending)}
        landed_at = now or _now()
        chunks: list[str] = []
        for entry in pending:
            supersedes = entry.supersedes
            if supersedes.startswith("pending:"):
                supersedes = f"{mapping[supersedes.split(':', 1)[1]]:03d}"
            elif supersedes != "none":
                supersedes = f"{int(supersedes.lstrip('#')):03d}"
            body = _resolve_bytes(entry.body.encode("utf-8"), mapping, entry.key).decode("utf-8")
            chunks.append(format_entry(
                id=mapping[entry.key], date=landed_at, agent=entry.agent,
                status=entry.status, topics=list(entry.topics), commits=entry.commits,
                refs=_resolve_bytes(entry.refs.encode("utf-8"), mapping, entry.key).decode("utf-8"),
                supersedes=supersedes, tokens=estimate_tokens(body),
                body=body, observed_at=entry.observed_at, completed_at=entry.completed_at,
            ))
        separator = b"" if not current or current.endswith(b"\n\n") else (
            b"\n" if current.endswith(b"\n") else b"\n\n"
        )
        new_history = current + separator + "\n".join(chunks).encode("utf-8")
        _parse(new_history, "landed HISTORY.md")
        doc_updates: dict[Path, tuple[bytes, bytes]] = {}
        for path in _reference_files(repo_root):
            original = path.read_bytes()
            if PENDING_REF.search(original):
                updated = _resolve_bytes(original, mapping, str(path.relative_to(repo_root)))
                doc_updates[path] = (original, updated)

        index_path = repo_root / "HISTORY_INDEX.md"
        index_before = index_path.read_bytes() if index_path.exists() else None
        try:
            history_path.write_bytes(new_history)
            for path, (_original, updated) in doc_updates.items():
                path.write_bytes(updated)
            rebuild(history_path, index_path)
        except Exception as exc:
            history_path.write_bytes(current)
            for path, (original, _updated) in doc_updates.items():
                path.write_bytes(original)
            if index_before is not None:
                index_path.write_bytes(index_before)
            raise LandError(f"landing rolled back: {exc}") from exc
        for entry in pending:
            entry.path.unlink()
        if report is not None:
            relanded = {**relanded, **{
                int(match.group(1)): entry.key for entry in pending
                if (match := RELANDED_KEY.match(entry.key))
            }}
            report.extend(_renumber_report(repo_root, relanded, mapping, new_history))
        last_id = next_id + len(pending) - 1
        (derived or _default_derived(agent))(repo_root, last_id)
        return list(range(next_id, last_id + 1))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Land pending HISTORY entries.")
    parser.add_argument("--agent", required=True)
    parser.add_argument("--base", default="origin/main")
    args = parser.parse_args(argv)
    report: list[str] = []
    try:
        ids = land_pending(REPO_ROOT, base_ref=args.base, agent=args.agent, report=report)
    except LandError as exc:
        for line in report:
            print(f"[land] {line}", file=sys.stderr)
        print(f"[land] STOPPED: {exc}", file=sys.stderr)
        return 1
    for line in report:
        print(f"[land] {line}")
    print(
        f"[land] landed #{ids[0]:03d}-#{ids[-1]:03d}. Stage HISTORY.md, the derived files "
        f"and the removed {PENDING_DIRNAME}/ files (git add -A {PENDING_DIRNAME})."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
