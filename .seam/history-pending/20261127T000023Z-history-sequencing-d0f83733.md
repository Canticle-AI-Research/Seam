---BEGIN-PENDING-ENTRY---
key: 20261127T000023Z-history-sequencing-d0f83733
observed_at: none
completed_at: 2026-11-27T00:00:23Z
agent: claude-opus-5-5
status: changed
topics: history, continuity, protocol, multi-agent, gates
commits: fix/history-entry-sequencing-20261126
refs: tools/history/land.py,tools/history/pending.py,tools/history/verify_pending.py,tools/history/new_entry.py,AGENTS.md
supersedes: 709
---
History-entry sequencing fix (operator requirement 2026-11-26: entries must
never collide; every change, addition, removal or manipulation is tracked;
the entry is part of completing a job; numbering happens at merge).

## Problem (verified before the change)

- `tools/history/new_entry.py` put its lock in each worktree's own git
  directory (by design, per its docstring), so the primary checkout and every
  linked worktree held different locks (red proof:
  `.seam/evidence/history-sequencing/red-lock-proof.log`).
- Every closeout rewrote `HISTORY_INDEX.md`, both history stream files,
  `.seam/cross_index.md` and renamed the cross-index archive file, so any two
  branches that recorded entries conflicted even with correct numbering.

## Change

- `tools/history/pending.py` (new): a completed job records one uniquely
  named, unnumbered pending entry under `.seam/history-pending/` with
  `observed_at`/`completed_at`; no HISTORY.md or derived-file edits.
- `tools/history/land.py` (new): run once before the PR. Under one lock in the
  git common directory it first unlands this branch's own never-merged tail
  back into pending files (atomic; references and derived files restored),
  refuses with every pending entry kept until HEAD contains `origin/main`,
  then numbers pending entries after main's latest in completion order (an
  entry lands after the one it supersedes), resolves `#pending:<key>`
  references in entry bodies, `refs`, and tracked Markdown (known keys only,
  never HISTORY.md's existing bytes), rolls back completely on any error, and
  runs the closeout chain. Re-landing renumbers `HISTORY#NNN`, ranges and
  `refs`; bare `#NNN` is reported for review, not rewritten, because the repo
  also uses `#NNN` for PRs and issues.
- `tools/history/verify_pending.py` (new): fails on unlanded pending files,
  unresolved pending references, a base HISTORY.md that is not a byte prefix,
  non-contiguous new ids, or new entries without `completed_at`. Run by
  required `repo-hygiene` (`.github/workflows/ci.yml`) and by the canonical
  pre-push hook against the pushed commit (`--rev`).
- `tools/history/new_entry.py`: lock in the git common directory
  (`history_lock`, shared by every worktree). `tools/history/history_lib.py`:
  `format_entry` writes optional `observed_at`/`completed_at`.
  `tools/history/closeout.py`: records a pending entry (`--slug`,
  `--observed-at`) instead of appending.
- Docs: AGENTS.md Session End and Invariants, REPO_LEDGER stable decision,
  CLAUDE.md, PROJECT_STATUS headline. The required regression line in
  `repo-hygiene` now also runs `tests/audit/test_history_sequencing.py`;
  `tests/audit/test_local_gates_match_ci.py` pin updated for it.

## Verification

- Tests written first: `tests/audit/test_history_sequencing.py`. Five witnessed
  red/green cycles recorded in session state (red: the test file against a
  `git archive HEAD` export of base code; green: the patched tree).
  `pytest tests/audit/test_history_sequencing.py`: 51 passed.
- Independent test verification by Fable (operator request), four rounds with
  mutation testing. Round 1 found four blocking defects (duplicate numbers
  across worktrees with a stuck loser, landing only once per branch, a
  non-atomic land, the reference glob rewriting HISTORY.md) plus four
  should-fix items and weak tests; round 2 found re-landing left
  already-resolved references stale; round 3 found ranges, `refs` and bare
  numbers unhandled and missing merge-first guidance; round 4 found the
  renumber report lost on a failed chain. Each was fixed and covered by tests;
  round 4 reported no blocking defect.
- Full suite with external tests, Docker and `seam-pgvector` started for that
  run only and both stopped afterwards (`pytest test_seam_all/
  tools/history/test_history_tools.py tools/streams/ tests/`): exit 0, no
  failures, no skips (log `full-suite-2.log` in the task evidence home). It
  ran before the round-4 fixes, which touch only `land.py` and the sequencing
  tests; those were re-run with the history, closeout and local-gate suites
  afterwards, all passing. An earlier run without the database service failed
  only on refused pgvector connections (environment), recorded as such.
- `ruff check` clean on the changed files.

## Bootstrap note

HISTORY#709 on this branch was appended with the old tool before this change
and has no `completed_at`. Landing this branch unlands it to a pending entry
and re-lands it as #709 with `completed_at` from its original date. Only this
never-merged branch copy changes; main stays append-only.

## Known limits

- Pre-push now refuses any push whose tree carries pending entries or is not
  based on current main, including work-in-progress pushes (in this repo a
  push is PR preparation).
- Bare `#NNN` references to re-landed entries need human review from the
  printed report.
- An emergency direct change to main bypasses the one-active-PR assumption;
  landing then refuses until the branch is updated.
---END-PENDING-ENTRY---
