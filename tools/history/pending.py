"""Pending (unnumbered) HISTORY entries recorded during work.

Operator rule (2026-11-26, HISTORY#709): work never writes numbered entries
or derived history artifacts. Each completed job records one uniquely named
pending file under ``.seam/history-pending/``. Files from different worktrees
or branches never conflict. ``python -m tools.history.land`` later assigns
numbers continuing from main, under the shared history lock, and rebuilds the
derived artifacts; required CI refuses a pull request that still carries
pending files.

Usage:
    python -m tools.history.pending record --agent claude-opus-5-5 \\
        --status changed --topics history,verify --slug short-name \\
        --refs HISTORY.md --supersedes 709 --body-file body.md \\
        [--observed-at 2026-11-26T09:00:00Z]
    python -m tools.history.pending list
"""
from __future__ import annotations

import argparse
import datetime as _dt
import re
import secrets
import sys
from dataclasses import dataclass
from pathlib import Path

from tools.history.history_lib import (
    BEGIN_RE,
    END_RE,
    REPO_ROOT,
    VALID_STATUS,
    parse_entries,
    read_history_bytes,
)

PENDING_DIRNAME = Path(".seam") / "history-pending"
BEGIN = "---BEGIN-PENDING-ENTRY---"
END = "---END-PENDING-ENTRY---"
TIMESTAMP = "%Y-%m-%dT%H:%M:%SZ"
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,47}$")
KEY_RE = re.compile(r"^\d{8}T\d{6}Z-[a-z0-9][a-z0-9-]{0,47}-[0-9a-f]{8}$")
FIELDS = (
    "key", "observed_at", "completed_at", "agent", "status",
    "topics", "commits", "refs", "supersedes",
)


class PendingError(ValueError):
    """A pending entry is malformed or refers to something that does not exist."""


@dataclass(frozen=True)
class PendingEntry:
    key: str
    observed_at: str | None
    completed_at: str
    agent: str
    status: str
    topics: tuple[str, ...]
    commits: str
    refs: str
    supersedes: str
    body: str
    path: Path


def pending_dir(repo_root: Path) -> Path:
    return Path(repo_root) / PENDING_DIRNAME


def _now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime(TIMESTAMP)


def _timestamp(value: str | None, field: str, *, required: bool) -> str | None:
    if value is None or value == "none":
        if required:
            raise PendingError(f"{field} is required")
        return None
    try:
        _dt.datetime.strptime(value, TIMESTAMP)
    except ValueError as exc:
        raise PendingError(f"{field} must be UTC {TIMESTAMP}") from exc
    return value


def _single_line(value: str, field: str) -> str:
    value = str(value).strip()
    if not value or "\n" in value or "\r" in value:
        raise PendingError(f"{field} must be one non-empty line")
    return value


def _check_body(body: str) -> str:
    body = body.strip("\n")
    if not body.strip():
        raise PendingError("body is empty")
    encoded = body.encode("utf-8")
    if BEGIN_RE.search(encoded) or END_RE.search(encoded) or BEGIN in body or END in body:
        raise PendingError("body must not contain entry marker lines")
    return body


def _validate_supersedes(repo_root: Path, value: str) -> str:
    value = _single_line(value, "supersedes")
    if value == "none":
        return value
    if value.startswith("pending:"):
        key = value.split(":", 1)[1]
        if not KEY_RE.fullmatch(key) or not (pending_dir(repo_root) / f"{key}.md").is_file():
            raise PendingError(f"supersedes names unknown pending entry {key!r}")
        return value
    try:
        target = int(value.lstrip("#"))
    except ValueError as exc:
        raise PendingError("supersedes must be 'none', an entry id, or pending:<key>") from exc
    data = read_history_bytes(Path(repo_root) / "HISTORY.md")
    if target not in {entry.id for entry in (parse_entries(data) if data else [])}:
        raise PendingError(f"supersedes names missing entry #{target:03d}")
    return str(target)


def write_pending(
    repo_root: Path,
    *,
    agent: str,
    status: str,
    topics: list[str] | tuple[str, ...],
    commits: str,
    refs: str,
    supersedes: str,
    body: str,
    slug: str,
    observed_at: str | None = None,
    completed_at: str | None = None,
    key: str | None = None,
) -> Path:
    """Validate and write one pending entry; never overwrites an existing file.

    ``key`` (from :func:`new_key`) lets a caller know keys before writing, e.g.
    to rewrite references among several entries; otherwise one is generated.
    """
    repo_root = Path(repo_root)
    if status not in VALID_STATUS:
        raise PendingError(f"invalid status {status!r}")
    topic_list = [t.strip() for t in topics if t.strip()]
    if not topic_list or any("," in t or "\n" in t for t in topic_list):
        raise PendingError("topics must be a non-empty list of single tags")
    if not SLUG_RE.fullmatch(slug):
        raise PendingError("slug must be lowercase letters, digits and hyphens")
    completed = _timestamp(completed_at or _now(), "completed_at", required=True)
    observed = _timestamp(observed_at, "observed_at", required=False)
    fields = {
        "observed_at": observed or "none",
        "completed_at": completed,
        "agent": _single_line(agent, "agent"),
        "status": status,
        "topics": ", ".join(topic_list),
        "commits": _single_line(commits, "commits"),
        "refs": _single_line(refs, "refs"),
        "supersedes": _validate_supersedes(repo_root, supersedes),
    }
    text_body = _check_body(body)
    stamp = completed.replace("-", "").replace(":", "")
    directory = pending_dir(repo_root)
    directory.mkdir(parents=True, exist_ok=True)
    if key is not None and (not KEY_RE.fullmatch(key) or not key.startswith(f"{stamp}-{slug}-")):
        raise PendingError("key must come from new_key(slug, completed_at)")
    for _attempt in range(1 if key is not None else 8):
        key = key or f"{stamp}-{slug}-{secrets.token_hex(4)}"
        path = directory / f"{key}.md"
        header = "\n".join(f"{name}: {value}" for name, value in {"key": key, **fields}.items())
        content = f"{BEGIN}\n{header}\n---\n{text_body}\n{END}\n"
        try:
            with path.open("x", encoding="utf-8") as handle:
                handle.write(content)
        except FileExistsError:
            key = None
            continue
        return path
    raise PendingError("could not allocate a unique pending key")


def new_key(slug: str, completed_at: str) -> str:
    """A fresh pending key for ``slug`` completed at ``completed_at``."""
    if not SLUG_RE.fullmatch(slug):
        raise PendingError("slug must be lowercase letters, digits and hyphens")
    stamp = _timestamp(completed_at, "completed_at", required=True).replace("-", "").replace(":", "")
    return f"{stamp}-{slug}-{secrets.token_hex(4)}"


def parse_pending(path: Path) -> PendingEntry:
    text = Path(path).read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) < 4 or lines[0] != BEGIN or lines[-1] != END:
        raise PendingError(f"{path.name}: missing pending entry markers")
    try:
        separator = lines.index("---", 1)
    except ValueError as exc:
        raise PendingError(f"{path.name}: no header/body separator") from exc
    fields: dict[str, str] = {}
    for line in lines[1:separator]:
        name, _, value = line.partition(":")
        fields[name.strip()] = value.strip()
    missing = [name for name in FIELDS if name not in fields]
    if missing:
        raise PendingError(f"{path.name}: missing fields {missing}")
    key = fields["key"]
    if not KEY_RE.fullmatch(key) or path.stem != key:
        raise PendingError(f"{path.name}: key does not match file name")
    if fields["status"] not in VALID_STATUS:
        raise PendingError(f"{path.name}: invalid status")
    supersedes = fields["supersedes"]
    if not (supersedes == "none" or re.fullmatch(r"#?\d+", supersedes)
            or (supersedes.startswith("pending:") and KEY_RE.fullmatch(supersedes[8:]))):
        raise PendingError(f"{path.name}: invalid supersedes {supersedes!r}")
    body = "\n".join(lines[separator + 1 : -1]).strip("\n")
    return PendingEntry(
        key=key,
        observed_at=_timestamp(fields["observed_at"], "observed_at", required=False),
        completed_at=_timestamp(fields["completed_at"], "completed_at", required=True),
        agent=fields["agent"],
        status=fields["status"],
        topics=tuple(t.strip() for t in fields["topics"].split(",") if t.strip()),
        commits=fields["commits"],
        refs=fields["refs"],
        supersedes=fields["supersedes"],
        body=_check_body(body),
        path=Path(path),
    )


def list_pending(repo_root: Path) -> list[PendingEntry]:
    """Every pending entry, in completion order (ties broken by key)."""
    directory = pending_dir(repo_root)
    if not directory.is_dir():
        return []
    entries = [parse_pending(path) for path in sorted(directory.glob("*.md"))]
    return sorted(entries, key=lambda entry: (entry.completed_at, entry.key))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Record or list pending HISTORY entries.")
    sub = parser.add_subparsers(dest="command", required=True)
    record = sub.add_parser("record")
    record.add_argument("--agent", required=True)
    record.add_argument("--status", required=True)
    record.add_argument("--topics", required=True)
    record.add_argument("--slug", required=True)
    record.add_argument("--commits", default="none")
    record.add_argument("--refs", default="none")
    record.add_argument("--supersedes", default="none")
    record.add_argument("--observed-at", default=None)
    record.add_argument("--body-file", required=True)
    sub.add_parser("list")
    args = parser.parse_args(argv)
    try:
        if args.command == "record":
            path = write_pending(
                REPO_ROOT,
                agent=args.agent,
                status=args.status,
                topics=args.topics.split(","),
                commits=args.commits,
                refs=args.refs,
                supersedes=args.supersedes,
                body=Path(args.body_file).read_text(encoding="utf-8"),
                slug=args.slug,
                observed_at=args.observed_at,
            )
            print(f"Recorded pending entry {path.relative_to(REPO_ROOT)}")
            return 0
        for entry in list_pending(REPO_ROOT):
            print(f"{entry.completed_at}  {entry.key}  {entry.status}  {entry.topics}")
        return 0
    except PendingError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
