# SEAM Project Status

This file routes current operating state. Detail lives in the status streams;
chronology lives in `HISTORY.md`. Plans are not implementation evidence.

## Current headline

**2026-12-01 — security safe-set lock bump in protected delivery (issue #321).**
`uv.lock` moves aiohttp, certifi, filelock, multidict, oauthlib, pillow,
setuptools, yarl and the opentelemetry packages to patched versions with no
pin change. The full local suite and a recall control on the unmodified lock
both cleared; the 0.528308 LoCoMo baseline is stale against current main. See
the HISTORY entries landed with this change. Issue #321 stays open for the
risky set (sentence-transformers, transformers, mem0ai, chromadb). Next: the
Python move (3.14 primary, 3.15 advisory), chromadb replacement scoping, the
`verify_merge` gaps, then the independent SEAM Doctor review.

**2026-11-26 — history entries no longer collide (in protected delivery).**
Work records unnumbered pending entries under `.seam/history-pending/`;
`python -m tools.history.land` numbers them after main under one lock shared
by every worktree; required CI and pre-push run `tools.history.verify_pending`.
See AGENTS.md Session End and HISTORY#709 onward. PR #322 and #323 deliveries
are merged and verified; next: security PR #321, the `verify_merge` gaps, then
the independent SEAM Doctor review.

**2026-11-26 — closeout-queue retirement merged and verified (PR #322).**
Merge commit `35d5648` passed exact-main `verify_merge` with every canonical
gate; the queue admits normally. Dependabot security PRs were closed into
tracking issue #321, which is the next delivery. Three `verify_merge` protocol
gaps found during verification are open; see HISTORY#705. The delivery plan's
next action remains the independent SEAM Doctor review. The 2026-11-25
headline below is the historical boundary before merge.

**2026-11-25 — closeout queue unblocked; retirement path in protected delivery.**
Admission had failed closed since the protocol-completion delivery on eleven
stale SessionEnd requests in the primary queue and one qualified receipt whose
five superseded requests were lost. Under a recorded one-time operator
exception, an admission-only `closeout_queue retire` path was added and the
twelve records were retired; `closeout_queue admit` now reports no pending
request. Retirement grants admission only. See HISTORY#702 and
`docs/SOP_AGENT_ORCHESTRATION.md`. The delivery plan's recorded next action is
unchanged: independent SEAM Doctor review under its exact-source and
independent-review gates. Earlier headlines below are historical boundaries.

**Reviewed retention repair committed; protected delivery in progress.**
The genuine successor completed canonical admission with the original base and
all 21 witnessed TDD cycles preserved. Normal signed commit `5c8a11c` contains
the reviewed retention repair and HISTORY#699 continuity; the installed hook
was refreshed normally. See HISTORY#700. The corrected recovery source is
Primary `.git/seam-consolidation-20261017/successor-2-durable-handoff-recovered.md`;
current durable delivery evidence is `successor-3-handoff.md` in that directory.
Independent exact-commit assurance, hosted checks, qualified supersession,
protected merge and actual resulting-main verification remain required.
Earlier headlines below are historical boundaries.

**Retention gate repair reviewed and audit passed; genuine successor required.**
Normal push exposed a conflict between retained-worktree policy and the hook's
blanket dirty-worktree rejection. The narrow repair validates exact, unexpired
shared-ledger retention records and fails closed on Git errors and ambiguous
JSON. Independent source review passed. Current cut-off audit evidence records
3694 passed, 65 external tests deselected, zero failures or skips; see HISTORY#699
and Primary `.git/seam-consolidation-20261017/successor-2-cutoff-audit.json`.
Actual automatic compaction is recorded with the existing checkpoint and
`HANDOFF_REQUIRED`. All 21 witnessed cycles and ancestor obligations remain.
HEAD is `f47b7a76dedef3efb6bcf606fb5f581163c3d4cd`; the retention repair is
uncommitted. No push, hosted CI, qualified supersession, merge or resulting-main
acceptance occurred. Resume from the unique `successor-2-result.md` in that same
evidence directory. Earlier headlines are preserved historical boundaries.

**Fresh successor repairs reviewed; full local audit passed.**
The genuine successor preserved the original comparison base and all inherited
TDD cycles, dispositioned the additional predecessor request, and completed
canonical chained admission. The shell integration cwd fixtures now pass with
test artifacts outside the source checkout; runtime shell permissions are
unchanged. The existing workspace lifecycle policy from `484a5600` is adopted
with its original authority and pointers, preserving successor documentation.
Independent review passed for those exact changes. The full non-external audit
passed; exact command, scope and log hash are in HISTORY#698 and Primary
`.git/seam-consolidation-20261017/successor-2-audit.json`.
Managed-reference closeout, exact committed assurance, hosted CI, qualification,
protected merge and resulting-main verification remain pending. Earlier recovery
headlines below describe preserved historical boundaries.

**Restoration reconciled; fresh successor required after actual compaction.**
The current root admitted the reviewed successor-chain repair and preserved
inherited TDD. Restored root contents and immutable inventory now validate
within the captured archive scope. The existing cleanup policy and its suspended
shared ledger govern consolidation; pending local policy text awaits reconciliation.
The interrupted shell-fixture correction is incomplete: cut-off testing exposes
two neighboring cwd fixtures, while the runtime security boundary remains correct.
A later automatic compaction (distinct from the dispatcher interruption) requires
handoff and blocks this root's assurance and qualification. See HISTORY#697 and
primary `.git/seam-consolidation-20261017/FINAL_HANDOFF.md`. The branch remains
local and uncommitted; earlier headlines below describe historical boundaries.


**Recovery handoff required; publication remains blocked.**
After the HISTORY#695 checkpoint, this root experienced actual automatic
compaction. The canonical guardian records `HANDOFF_REQUIRED` with a missing
guardian checkpoint; the external manual checkpoint is not retrospective usage
evidence. Session identity was preserved. An independent BLOCKED closeout receipt
for commit `1cfa0e3` is stored without superseding any predecessor. HISTORY#696
and external `finalization-20261017/FINAL_HANDOFF.md` preserve the serial recovery
boundary. A genuinely fresh root and authoritative context for the disappeared
worktrees are required before assurance can resume. No publication is claimed.

**Exact-candidate assurance blocked by disappeared worktrees.**
Independent review of committed candidate `0fc2cec` confirms the source,
original-base TDD, full non-external audit and continuity evidence, but the
successor inventory gate fails: eleven roots present at activation are now
absent. Repeated real-filesystem inspection finds twelve roots against the
immutable twenty-three-root binding; no original queue record is missing.
The cause and authorized disposition of those removals are unknown. Preserve
all bindings and evidence; do not rewrite inventory or create placeholder roots.
HISTORY#695 and external `finalization-20261017/ASSURANCE_BLOCKED.md` record the
exact blocker. Operator removal/restoration context is requested. No assurance
PASS, release qualification, push, PR, merge or resulting-main verification.
GitHub main remains `79c40b55` and the refreshed open-PR list is empty.


**Genuine successor activated; full non-external audit passed (local candidate).**
The original repair branch is restored with every retained evidence hash intact.
Both primary administrative tails have independently reviewed admission-only
dispositions; their BLOCKED receipts remain unchanged. The original five TDD
cycles are preserved and later witnessed cycles cover the full original-base
runtime delta. The Unicode fix and the real-Git administrative-state ignore fix
have independent source-adoption approval. The full `tests/audit/ -m "not external"`
run exits zero in the dedicated Python 3.12 environment using existing offline
model cache. Exact command, log hash and scope: HISTORY#694 and the external
`finalization-20261017/audit-result.json`. Managed references, exact committed
assurance, required CI, stored qualification, protected merge and resulting-main
verification are the remaining delivery gates. No repair push or merge claimed.
Older recovery headlines below remain historical; no predecessor was reset.


**Resumed Unicode repair reviewed; genuine successor required (local only).**
Independent Astra source-adoption review passes the repaired no-BOM UTF-16/32
result detection, with 201 affected tests and actual retained-bundle probes
passing. This supersedes the earlier Unicode source blocker, not release gates.
The resumed root then experienced actual unexpected compaction and recorded
HANDOFF_REQUIRED without inventing a checkpoint or changing its identity.
See HISTORY#693 (correcting #692) and
`../serial-recovery-20261017/resumed-20261017/RESUME_HANDOFF.md`.
Source adoption, full original-base TDD reconciliation, administrative tails,
full audit, managed-reference review, exact committed assurance, CI and protected
merge remain pending. No repair push or merge; GitHub open PR read returned none.
Frozen evidence and all predecessor recovery states remain preserved.

**Serial bootstrap review blocked (local only).** The affected successor suite
passes, but independent review identified seven remaining recovery defects.
The serial root also recorded an actual checkpoint-present unexpected compaction;
its assurance and qualification require a genuine successor. See HISTORY#689 and
`../serial-recovery-20261017/REVIEW.md`. Preserve the earlier cut-off and all
evidence. Source adoption, push, CI, qualification and merge remain pending.

**External bootstrap cut-off (local only).** Successor recovery implementation
is incomplete and independently unqualified. A new unplanned compaction requires
handoff; the administrative authority prototype must be replaced before use.
See HISTORY#688 and `../successor-review-20261017/SUCCESSOR_RECOVERY.md`.
The preserved source checkpoint and its blocked evidence remain unchanged.

**2026-10-17 — PR #313 documentation delivery verified; protocol completion
repair tracked separately.** PR #313 merged as
`79c40b55f8aea7a6615bdccf4b331b41dd46a362` after required checks and stored
independent qualification; its actual resulting-main verification passed.
The subsequent audit found stale resume pointers, early session-state writes,
unreconciled unexpected compaction, and a final edit after assurance. Those
process failures remain historical facts; successful delivery does not erase them.

Use the [current handoff](docs/handoffs/INDEX.md) and
[delivery plan](docs/delivery/current.json) to resolve the repair's completion.
Run `python -m tools.agents.delivery_status`: only verified completion evidence
advances to the plan's next action. Missing evidence means finish or reproduce
verification, not repeat the already delivered PR #313 documentation task.
Independent Doctor is the conditional next review. Licensing and the exact
Suite 2.4.1rc1 TestPyPI acceptance remain complete; deferred features and
production publication remain held. See HISTORY#687 and the
[completion audit](docs/audits/2026-10-17-protocol-completion.md).

**Repair checkpoint is in progress, not delivered.** An actual automatic
compaction during this repair was recorded with its existing checkpoint and
prior `COMPACT_AT_MILESTONE` action. The guardian requires handoff and blocks
this session's assurance and qualification. A genuine successor must first
reconcile inherited scope and pending recovery records; normal initialization
does not yet implement that transition. Preserve base
`79c40b55f8aea7a6615bdccf4b331b41dd46a362`. No repair push, merge, or resulting-main
acceptance is claimed.

The dated headlines below preserve earlier checkpoints, including their
then-pending actions; they do not override this current route.

**2026-10-16 — protocol repair delivered; finite current-built documentation
review active.** PR #312's candidate `0cab587` received required CI and independent
qualification before protected merge as `6498e293259572181c268b40ae2503fa67131c99`;
all 11 actual exact-main gates passed. The repair enforces aware check start ≤
completion ≤ qualification ≤ merge before local gates or success output. The
historical PR #305 qualification-announcement evidence gap remains Partial; later
green checks do not prove missing prior phases. See HISTORY#685, the
[bounded retrospective](docs/audits/2026-10-16-protocol-retrospective.md), and
the [current handoff](docs/handoffs/INDEX.md).

The current owner task is the remaining finite current-built documentation and
disposition review. Its bounded source and mechanical closeout belongs in the
[documentation closeout report](docs/audits/2026-10-16-current-built-documentation-closeout.md);
it does not establish whole-wiki semantic acceptance or readiness of unbuilt
features. Licensing is complete through PR #286 and PR #288, and Suite 2.4.1rc1 TestPyPI
delivery plus downloaded-install acceptance is complete in HISTORY#680.
Independent Doctor work follows only after this review's signoff and its own
existing gates. Formation, batching, skills, reports, comparator recovery and
other research remain held; they cannot extend this finish line.

The original eight source/site PRs remain closed without merge, with exact tips
preserved and unfinished acceptance in recovery issues. PR #311's original
backlog/hooks/check delivery remains preserved, and PR #312's chronology
enforcement is delivered on main. See the [disposition receipt](docs/audits/evidence/2026-10-16-pr-closeout/original-pr-dispositions.json)
and [PR completion policy](docs/PR_LIFECYCLE.md). No production publication,
deployment, provider/model execution or license change belongs to this repair.
Older headlines below retain their dated historical state.

**2026-10-14 — Suite TestPyPI publication and downloaded installs verified.**
[seam-suite 2.4.1rc1](https://test.pypi.org/project/seam-suite/2.4.1rc1/) is live.
[Publisher run38562182535](https://github.com/Canticle-AI-Research/Seam/actions/runs/38562182535)
passed on source `7b96a012784296989958e1774dbb8a0f52c3bfed` after PR #308's
clean-checkout snapshot repair. Exact wheel/sdist filenames, sizes and SHA256
match the preparation receipt and independent public downloads. Each downloaded
format passed eight installed smoke cases and dependency checks. Licensing is
finished (PR #286); publisher access is resolved. First failed attempt remains
recorded with no upload. Next runtime recovery is bounded embedding batching
R2/issue #292. See HISTORY#680, [release evidence](docs/audits/evidence/2026-10-14-testpypi-release/live-readback.json)
and the [current handoff](docs/handoffs/INDEX.md). This is TestPyPI acceptance;
production publication and broader product acceptance retain their own gates.

**2026-10-14 — publisher integrated; clean-checkout snapshot repair qualified.**
PR #307 merged at `76d42b59d9ac85e831956d0ed340da8200448bea` after independent
exact-state qualification and required/package checks. Its first TestPyPI run
stopped before upload because the tracked snapshot predates the latest history.
The follow-up generates a runner-local snapshot from exact checked-out history;
all six strict gates pass in a fresh shared clone and 33 publisher tests pass.
Independent successor review passes. Protected repair admission and a new
exact-main dispatch remain next. No upload has occurred; licensing is finished.
See HISTORY#679 and [current handoff](docs/handoffs/INDEX.md).

**2026-10-14 — TestPyPI publisher locally qualified; protected merge and upload next.**
The operator configured the GitHub Actions secret `TEST_PYPI` and authorized
TestPyPI publication. A dedicated main-only publisher binds exact source,
artifacts and receipt hashes before upload, then verifies public file hashes
and fresh downloaded installs. Independent successor review passes. Publisher
and manifest audit tests pass (73 cases across the two named suites); locally
built wheel and sdist each pass eight installed smokes and dependency checks.
No upload has occurred yet. Licensing is finished (PR #286). Branch recovery
closeout is merged in PR #305; embedding batching R2/issue #292 remains the
next runtime recovery. See HISTORY#676 and the [current handoff](docs/handoffs/INDEX.md).
Older headlines below are historical snapshots.

**2026-10-14 — branch audit complete; admitted recoveries merged and live.**
All30original source/site branches inspected. Fifteen retired only after useful
work admission or explicit preserved disposition;15useful tips remain unchanged
(11source/fourwebsite), mapped to12tracked recovery lanes. Source PR304 merged
ffd4e98 with independent exact-state qualification and all required/package
checks passing. Website PR35 merged6b6ef1d; production Pages/worker builds pass
and all8changed public pages match main. Source worktree, temporary delivery
branches and preview server are finished. R5factual/wiki recovery is complete;
next bounded runtime recovery is R2batching, issue292. See HISTORY#675,
[closeout evidence](docs/audits/2026-10-14-branch-recovery-closeout.md),
[plan](docs/roadmap/BRANCH_RECOVERY.md) and current handoff. Public-v5 install
qualification passes; publisher access and recorded runner/security/site baseline
conditions remain. No upload/provider calls; no full-suite green claim.
Older headlines below are historical preparation snapshots.

**2026-10-14 — factual recovery independently qualified; protected admission next.**
Source PR277→278 useful facts/glossary/wiki work is recovered on the current
follow-up, with 73 passing checker/wiki cases and independent successor PASS.
The original blocked review stays preserved. Fresh public-v5 wheel/sdist each
pass exact membership/legal checks and eight installed smokes; this supersedes
v4 for updated README metadata. No upload occurred. The active-lock update is
qualified separately; all30 branch dispositions remain mapped. Eleven original
branches are retired and nineteen retained at preparation; master263 records
final live retirement readbacks. Website PR14/31 recovery requires protected
merge, production deployment and served-byte verification. See HISTORY#674,
[recovery evidence](docs/audits/2026-10-14-factual-doc-recovery.md) and the
[current handoff](docs/handoffs/INDEX.md). Older headlines below are historical.

**2026-10-14 — initial branch recovery integrated; verified retirement underway.**
[PR #303](https://github.com/Canticle-AI-Research/Seam/pull/303) merged at
`efa7962efbcdcd394ee9e4d1dae4a7ac7a390cdd` with independent exact-state
qualification, all three required checks and package CI passing. All 30 original
source/site branches were audited; 11 are now retired with useful work admitted
or explicitly superseded and exact historical tips preserved. Nineteen original
branches remain (13 source/six site), mapped to the [recovery plan](docs/roadmap/BRANCH_RECOVERY.md)
and [master #263](https://github.com/Canticle-AI-Research/Seam/issues/263).
Source factual/glossary/wiki recovery and website operator-doc recovery are the
next active delivery scopes. The narrow urllib3 active-lock refresh independently
passes a fresh locked install/eight smokes; historical evidence is unchanged.
See HISTORY#673, [retirement evidence](docs/audits/2026-10-14-branch-retirement-and-lock.md)
and [the current handoff](docs/handoffs/INDEX.md).

The cache no-op recovery and four verbatim research documents are on main;
future batching/skills/formation/report work remains explicitly unintegrated.
The owned PG fixture passes 47 managed-daemon real cases, but advisory shared-runner
startup still fails before its actual tests (issue #293). Full suites are not
claimed green. TestPyPI access remains external; no upload occurred. The exact
public-v4 package evidence supersedes old v3 for current runtime bytes. Website
safety PR #34 is live with four changed resources verified. Older dated headlines
below preserve historical state; use this headline/current handoff for next action.

**2026-10-14 — Suite release candidate integrated; website verified live.**
[PR #288](https://github.com/Canticle-AI-Research/Seam/pull/288) merged at
`6c6ecd13490c9b675a77f246573491824313343c` after independent exact-state
qualification, all required checks, separate wheel/sdist package CI and five
native-launcher jobs passed on its final head. Supported default CLI, TUI,
HTTP and MCP installation flows pass; source/package license drift guards are
active. Website [PR #33](https://github.com/BlackhatShiftey/Cantlicle/pull/33)
is deployed and eleven public pages plus pricing/download scripts match the
reviewed source. PR #266 is closed as superseded; fourteen obsolete remote
branches were removed with preservation/disposition proof. Unique work remains.

**Next dependency: TestPyPI publisher access**, then exact upload/hash readback
and a fresh downloaded installation. No package upload, production release or
live MCP registration occurred. Stable website downloads remain unavailable
until a supported production release is verified. Full browser-product
acceptance remains separate. Advisory PostgreSQL CI failed before tests because
the shared runner's Docker daemon was unavailable; extended local tests retain
unchanged browser-export timeouts and blocked encoding downloads. The full
repository suite is not claimed green. Pinned [issue #287](https://github.com/Canticle-AI-Research/Seam/issues/287)
remains the manual GitHub About setting reminder. See HISTORY#669,
[the current handoff](docs/handoffs/INDEX.md), [release flow](docs/RELEASE_FLOW.md)
and [packaging status](docs/status/packaging-licensing.md).

**2026-10-14 — current Suite licensing reconciled for first launch.** The
recorded owner decision from PR #266 is carried onto current main: proprietary
Suite with free personal, noncommercial self-hosting; business and organizational
use require a separate written agreement. The exact implementation manifest,
notices and package license metadata cover this current candidate. Runtime
source and historical license files are unchanged. See HISTORY#665 and
[the licensing report](docs/audits/2026-10-14-licensing-reconciliation.md).
Independent review and protected-PR checks govern integration; package
publishing, website deployment and PR #266's remaining release/MCP work are
separate. No legacy user migration or rollback path is part of this task.

**2026-10-09 — launcher candidate integrated; native qualification pending.**
The independently reviewed change preserves a nonempty `SEAM_DB_PATH` in the
managed command shims and keeps the managed default when it is unset or empty.
See [database path selection](docs/SEAM_OPERATOR_GUIDE.md#database-path-selection)
and HISTORY#662–664. The candidate is reconciled normally with current main;
its runtime bytes and the independently approved three-file native verifier
are preserved. The first native workflow failed validation before allocation;
its independently reviewed context correction supplies actual hosted-runner
metadata at the qualification step. Five standard hosted OS/Python jobs must
actually succeed and
emit qualified receipts on the final exact head, alongside required/advisory
checks and final review, before merge. Local fixtures are limited evidence.
Existing installed shims require regeneration. Future Doctor corpus
discovery/repair remains planned. Full documentation, website parity and
licensing signoff remain open; no package or effective license change follows.

**2026-10-07 — documentation safeguards merged; runbook corrections published for review.**
[PR #279](https://github.com/Canticle-AI-Research/Seam/pull/279) merged at
`582bf0ca04be5eb44879a06c5589167d3ccf4bf3`. Generated CLI definitions and
canonical shared links have an explicit update/check workflow and prose-review
queue; see [documentation safeguards](docs/DOCUMENTATION_SAFEGUARDS.md).
The branch `codex/docs-current-authority-20261006` corrects source-backed
installer and troubleshooting instructions, including preservation of existing
operator env files and failed benchmark evidence. See the
[installer guide](installers/README.md) and [troubleshooting](docs/errors.md).
The corrections are published for review in
[PR #281](https://github.com/Canticle-AI-Research/Seam/pull/281); required CI must
pass before merge. The exhaustive documentation audit, website equivalence and
licensing reconciliation remain unfinished. Pricing reconciliation is separate
from these factual fixes. Package publication and effective license changes
remain paused. Mechanical gates do not establish full documentation correctness.

**2026-09-14 — Claude.ai benchmark transport candidate.** The operator's
roughly $50 is on Claude.ai, not the API Console. The explicit
[`claude-code` answerer/judge](docs/CLAUDE_CODE_BENCHMARKS.md) uses the
existing subscription login with API credentials excluded. Real one-case
quickstart answering/judging has succeeded; this establishes provider wiring,
not a chunking baseline or improvement. See HISTORY#646 and the
[current handoff](docs/handoffs/INDEX.md) for verification and delivery state.
M1 has an audit candidate on draft PR #264, still unqualified because its
helper lacks historical test-first evidence. M1 acceptance, B1 metadata and
E1 evaluation design remain the prerequisites for M2; provider setup and
website deployment must not displace that formation work.

**2026-09-12 — memory formation is the active priority.** The
[detailed roadmap](docs/roadmap/MEMORY_FORMATION.md) preserves the recovered
chunking/temporal-entity direction and defines setup, dependency-ordered work
streams and parallel scopes. Start with M1's current-code/history audit; B1
(BIL-3 design), E1 (Anthropic/evaluation setup) and P0 (report-home discovery)
can follow alongside it after the documentation merge. The diagnosis remains
a hypothesis. No formation implementation, BIL-3 support, paid benchmark or
website deployment was performed in this planning slice. See HISTORY#645 and
the [current handoff](docs/handoffs/INDEX.md).

**2026-09-08 naming candidate:** `seam-suite` 2.4.1rc1 names the self-hosted
Suite; SEAM Client names the paid API and its WebUI; `seam-sdk` remains private
paid delivery. The existing `seam-client` wheel remains a Python HTTP client.
TestPyPI must precede production publication. Artifact eligibility and test
publisher access remain open; see [the procedure](docs/TESTPYPI.md) and
HISTORY#642. This branch candidate does not publish a package.

**2026-09-07 — R2 is complete and S8 is frozen on protected main through
PR #254 at `2f9a96b9`.** Candidate `a6715c2f` passed the three required checks
and PostgreSQL integration, received an independently authored and validated
release receipt, and merged through the protected PR path. The resulting
main tree is identical to the qualified candidate; the same required checks
and PostgreSQL integration passed on exact main. HISTORY#641 records the
publication boundary and [current handoff](docs/handoffs/INDEX.md).

The [S8 gate matrix](tests/docs/s8-completion.md) covers all prerequisites and
original mechanism exits; [backend evidence](tests/docs/r2-backend-parity.md)
separates exact parity from selected-corpus work, cache/page storage, ANN recall
and synthetic cost measurements. The SQL-tail decision is recorded and
`legacy-weighted/1` remains the compatibility default. S9 qualification and
Promotion, S10 release/deployment proof, and operator-product acceptance remain
open. No benchmark quality improvement or hosted-production claim follows
from this freeze.

The previous surface-first score-campaign sequence is superseded by the
new roadmap. Surface and packaging acceptance remain required for their
products; the [launch plan](docs/roadmap/SEAM_LAUNCH.md) is retained as that
backlog. The [L1 packet](docs/audits/2026-09-06-l1-packaging-migration.md)
continues to record private SDK and artifact/customer-delivery blockers.
Score aspirations require a named benchmark, metric and agreed conditions;
existing correctness and required CI checks continue throughout.

The TUI and browser prototype are existing implementation inputs. Review,
curation, health, real backend acknowledgements, credential handling, and the
independently loadable graph/database/glassbox sections need acceptance evidence.
Use the [surface stream](docs/status/surfaces.md) for those boundaries.

GitHub currently reports the canonical repository as public. Root package
metadata declares the `seam-suite` 2.4.1rc1 early-access candidate;
the current personal-use license is reconciled as described above, and the
TestPyPI verification and production release boundary remain. The
[packaging stream](docs/status/packaging-licensing.md) separates source visibility,
existing releases, future artifact eligibility, and migration work. No naming
change in these docs publishes a package or deploys a service.

## Status streams

| stream | covers |
|---|---|
| [`retrieval`](docs/status/retrieval.md) | ranking policies, legs, fusion, the open ablation gate |
| [`benchmarks`](docs/status/benchmarks.md) | LoCoMo, WANDR, BEAM, integrity levels, recorded audits |
| [`surfaces`](docs/status/surfaces.md) | CLI, shell, TUI, webui, REST, MCP, SDK, installers |
| [`compression-visual`](docs/status/compression-visual.md) | MIRL/RC, SEAM-LX/1, SEAM-HS/1 surfaces |
| [`packaging-licensing`](docs/status/packaging-licensing.md) | distribution shape, licensing, public/private boundary |
| [`protocol-continuity`](docs/status/protocol-continuity.md) | history protocol, streams, routing, context budget |
| [`operations`](docs/status/operations.md) | pgvector, Docker, CI, guardrails, operator workflows |
| [`workspace`](docs/status/workspace.md) | worktrees, branch/PR aliases, coupled repositories, local artifacts, overlap, and cleanup boundaries |
| [`deferred`](docs/status/deferred.md) | explicitly parked backlog |

Index and routing hints: [`docs/status/index.md`](docs/status/index.md)

## Provenance of this router

The previous pre-router status file accumulated 143 stacked update blocks and
was preserved verbatim at
`docs/status_archive/2026-07-30-project-status-full.md`. The detailed
2026-08-12 router headline is preserved by that date's audit and handoff.
Chronology remains append-only in `HISTORY.md`; current durable facts live in
the status streams and `REPO_LEDGER.md`.

Verify the routed status surface with `python -m tools.status.verify_streams`.

## Working rule

When resuming:

1. Read `PROJECT_STATUS.md` (this file).
2. Read the relevant stream from `docs/status/index.md`.
3. Read `REPO_LEDGER.md`.
4. Read `HISTORY_INDEX.md`.
5. Read `docs/CODE_LAYOUT.md`.
6. Read `docs/DATA_ROUTING.md` when the task touches history, ledgers,
   maintenance records, routing, context budget, or auditability.
7. Read `SEAM_SPEC_V0.1.md` + `docs/MIRL_V1.md` when the task touches
   compilation, MIRL/IR, compression, PACK, retrieval, surfaces, codecs, the
   improvement loop, benchmarks, or design/measurement claims.
8. Pull only required history via
   `python -m tools.history.build_context_pack`.
