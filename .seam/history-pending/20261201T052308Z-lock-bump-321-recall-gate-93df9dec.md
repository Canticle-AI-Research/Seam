---BEGIN-PENDING-ENTRY---
key: 20261201T052308Z-lock-bump-321-recall-gate-93df9dec
observed_at: none
completed_at: 2026-12-01T05:23:08Z
agent: claude-fable-5-2
status: changed
topics: security, benchmark, locomo, verify
commits: fix/security-deps-20261129
refs: uv.lock
supersedes: pending:20261201T050604Z-lock-bump-321-safe-set-7d35da8c
---
Recall-gate result for the issue #321 safe-set lock bump (follow-up to the
in-progress lock-bump entry).

## Result

The control run finished. Same command on both locks: free LoCoMo recall,
first 100 cases, `--answerer none --judge none`, local BAAI/bge-small-en-v1.5,
SQLite path, same code at `a37a309`.

- Unmodified lock (control): `context_recall_mean` 0.6789269619
- Bumped lock (candidate):   `context_recall_mean` 0.6789269619
- Per-category values are identical (cat1 0.658763, cat2 0.716216,
  cat3 0.366800, cat4 0.863550).

The lock bump does not change recall on this slice, so the recall gate for the
safe set passes. The recorded baseline 0.528308 (2026-05-29) is stale against
current main; the current no-paid 100-case value on main is 0.678927. The
baseline number in issue #321 and REPO_LEDGER should be refreshed in a
separate change; it is not edited here.

## Evidence (ignored, `.seam/evidence/security-deps-321/`)

- `locomo-control.json` sha256 4e07a6356163ccb3130251831101f94551f6405d5d43849a337dae10355f15d3
- `locomo-recall.json` sha256 c905023dbcf2136b0f8cc24b9de65d93cdf2ef0dc448d6330f9c570052b9bda1
- Full-suite logs for the bumped lock on CPython 3.13.12 and on a scratch
  CPython 3.14.4 environment are stored beside them; both runs of
  `pytest tests/` exited 0 with no failures and no skips.

## Workspace

The control used a clean worktree `.worktrees/lock-control-20261201` (detached
at `a37a309`) and a scratch environment outside the repo; both are removed
after this entry, the worktree with `git worktree remove`.

## Next

Push and protected merge wait for operator authority. Then the Python move
(3.14.10 primary, 3.15.2 advisory lane) and the chromadb replacement scoping,
each as its own delivery.
---END-PENDING-ENTRY---
