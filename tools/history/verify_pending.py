"""Gate: history is landed, append-only and contiguous with base.

Required CI (``repo-hygiene``) and the canonical pre-push hook run this
(HISTORY#709). It fails when:
- any pending entry remains under ``.seam/history-pending/`` (land it with
  ``python -m tools.history.land``);
- HISTORY.md at the base ref is not a byte prefix of the checked HISTORY.md
  (an existing entry was edited or removed);
- entries added since the base are not numbered base-latest + 1, + 2, ...;
- an added entry lacks ``completed_at`` (numbers come only from landing);
- a tracked Markdown file still contains an unresolved ``HISTORY#pending:``.

``--rev`` checks a commit (the pre-push hook passes the pushed SHA); without
it the working tree is checked (CI checks out the commit under test).

Usage:
    python -m tools.history.verify_pending --base origin/main [--rev <sha>]
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from tools.history.history_lib import REPO_ROOT, parse_entries
from tools.history.land import LandError, base_history
from tools.history.pending import PENDING_DIRNAME, pending_dir

PENDING_TOKEN = "HISTORY#pending:"
# Only real keys count, so prose that names the placeholder form stays legal.
PENDING_PATTERN = r"#pending:[0-9]{8}T[0-9]{6}Z-"


def _git(repo_root: Path, *args: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(["git", *args], cwd=repo_root, capture_output=True)


def _pending_files(repo_root: Path, rev: str | None) -> list[str]:
    if rev is None:
        directory = pending_dir(repo_root)
        return sorted(p.name for p in directory.glob("*.md")) if directory.is_dir() else []
    listed = _git(repo_root, "ls-tree", "-r", "--name-only", rev, "--", f"{PENDING_DIRNAME}/")
    return [name for name in listed.stdout.decode().splitlines() if name.endswith(".md")]


def _history(repo_root: Path, rev: str | None) -> bytes:
    if rev is None:
        path = repo_root / "HISTORY.md"
        return path.read_bytes() if path.exists() else b""
    result = _git(repo_root, "show", f"{rev}:HISTORY.md")
    if result.returncode != 0:
        raise LandError(f"cannot read HISTORY.md at {rev}")
    return result.stdout


def _unresolved_references(repo_root: Path, rev: str | None) -> list[str]:
    args = ["grep", "-l"]
    if rev is None:
        args.append("--untracked")
    args += ["-E", PENDING_PATTERN]
    if rev is not None:
        args.append(rev)
    args += ["--", "*.md", f":(exclude){PENDING_DIRNAME}/*"]
    result = _git(repo_root, *args)
    if result.returncode not in (0, 1):
        return [f"(git grep failed: exit {result.returncode})"]
    names = result.stdout.decode().splitlines()
    return [name.split(":", 1)[1] if rev and ":" in name else name for name in names]


def verify_pending(
    repo_root: Path, base_ref: str = "origin/main", rev: str | None = None
) -> list[str]:
    repo_root = Path(repo_root)
    errors: list[str] = []
    unlanded = _pending_files(repo_root, rev)
    if unlanded:
        errors.append(
            f"{len(unlanded)} unlanded pending history entr{'y' if len(unlanded) == 1 else 'ies'} "
            f"in {PENDING_DIRNAME}/; run python -m tools.history.land before the PR"
        )
    unresolved = _unresolved_references(repo_root, rev)
    if unresolved:
        errors.append(f"unresolved {PENDING_TOKEN} references in: {', '.join(unresolved)}")
    try:
        base = base_history(repo_root, base_ref)
        current = _history(repo_root, rev)
    except LandError as exc:
        return errors + [str(exc)]
    if not current.startswith(base):
        return errors + [
            f"HISTORY.md at {base_ref} is not a byte prefix of the checked file; "
            "existing entries are append-only"
        ]
    try:
        base_entries = parse_entries(base) if base else []
        current_entries = parse_entries(current) if current else []
    except ValueError as exc:
        return errors + [f"HISTORY.md does not parse: {exc}"]
    start = (base_entries[-1].id + 1) if base_entries else 1
    added = current_entries[len(base_entries):]
    ids = [entry.id for entry in added]
    if ids != list(range(start, start + len(ids))):
        errors.append(f"new HISTORY entries are not contiguous from #{start:03d}: found {ids}")
    for entry in added:
        header = entry.raw.split(b"\n---\n", 1)[0]
        if b"\ncompleted_at: " not in header:
            errors.append(
                f"entry #{entry.id:03d} lacks completed_at; numbered entries come only from "
                "python -m tools.history.land"
            )
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify landed, contiguous HISTORY.")
    parser.add_argument("--base", default="origin/main")
    parser.add_argument("--rev", default=None, help="check this commit instead of the tree")
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    args = parser.parse_args(argv)
    errors = verify_pending(args.repo_root, args.base, args.rev)
    if errors:
        print("History sequencing FAILED:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("History sequencing OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
