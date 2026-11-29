# SEAM Repo Ledger

Last updated: 2026-11-26

This ledger is the stable engineering memory for repo-level decisions only.
Detailed session history, milestones, and plan transitions now live in `HISTORY.md`
and `HISTORY_INDEX.md`.

## Startup Read Order

`AGENTS.md` owns the canonical startup sequence. Follow the current handoff for
bounded task-specific reading; do not maintain a competing sequence here.

## Project Identity

- `SEAM`: Surface Encoded Agent Memory; runtime/tool identity
- Product/deployment names: `docs/PRODUCTS.md`; product acceptance backlog: `docs/roadmap/SEAM_LAUNCH.md` (HISTORY#634, priority revised HISTORY#645).
- Current operator order: licensing is complete through PR #286 and PR #288,
  and merge chronology repair is delivered through PR #312. PR #313 completed
  the finite current-built documentation/disposition review. The successor
  protocol-completion repair has a conditional delivery route in
  `docs/delivery/current.json`: resolve its verified completion before advancing
  to independent SEAM Doctor and its exact-source/review gates.
  Website scope is limited to SEAM documentation, licensing consistency and
  existing download destinations; broader website work is not a prerequisite.
  No licensing artifact change belongs to those remaining steps. The formation
  roadmap and its detailed dependency graph remain preserved, but do not
  override that order.
  Deferred formation, batching, skills and comparator recovery stay in their
  source-qualified issues until resumption. Plans do not establish implementation
  evidence or supersede the governing SEAM/MIRL contracts.
- `MIRL`: Machine Intermediate Representation Language; canonical memory IR
- Naming and representation glossary: [SEAM terminology](docs/TERMINOLOGY.md).
- Benchmark funding correction (HISTORY#646): use the explicit `claude-code`
  transport for the operator's funded Claude.ai account; `claude` remains the
  separately billed API route. Never substitute an inherited API key or copy
  OAuth credentials into API requests. Process-local reservations and CLI
  reported usage are not account debit evidence; see
  `docs/CLAUDE_CODE_BENCHMARKS.md`. A provider smoke does not complete the
  formation evaluation contract or qualify PR #264's separate M1 helper.
- `PACK`: derived prompt-time context representation
- `SEAM-LX/1`: exact machine-text envelope for lossless workflows
- `SEAM-HS/1`: lossless PNG-backed Holographic Surface for visual memory snapshots

## Stable Decisions

- **History-entry sequencing (2026-11-26).** Work never writes numbered
  HISTORY entries or derived history artifacts. Each completed job records one
  uniquely named pending entry under `.seam/history-pending/`; files from any
  number of worktrees or branches never conflict. `tools.history.land`, run
  once before the PR from a branch containing main, numbers them after main's
  latest under one lock in the git common directory (shared by every
  worktree), records `observed_at`/`completed_at` beside the landing `date`,
  resolves `pending:<key>` references, and runs the closeout chain. With one
  active PR, landing order equals merge order. Required `repo-hygiene` and the
  canonical pre-push hook run `tools.history.verify_pending` (no unlanded
  entries; base HISTORY.md a byte prefix; contiguous ids). See HISTORY#709.
- **Closeout-queue retirement (2026-11-25).** A SessionEnd request that can
  never be qualified, or a qualified receipt whose superseded requests were
  lost, leaves admission only through the operator-authorized, admission-only
  `closeout_queue retire` path. Each retirement needs an independent review
  artifact and an operator authorization manifest whose SHA-256 is pinned in
  HISTORY; records are immutable and byte-bound. Retirement never grants
  assurance, qualification, supersession, publication or merge authority, and
  successor admission never honours it. Queues without retirement records
  behave exactly as before. Same-OS-user authorship cannot be authenticated,
  the same accepted limit as administrative dispositions. See HISTORY#702 and
  `docs/SOP_AGENT_ORCHESTRATION.md`.
- **Genuine recovery successor admission (2026-10-17).** Preserve the original
  base and TDD prefix, bind every external recovery manifest and truthful
  checkpoint/result state, and keep administrative dispositions admission-only.
  Disposition files are local operational state excluded from Git source scope,
  while explicit queue inventory still validates their bytes. Final committed
  assurance and qualified supersession remain independent release gates.
  See HISTORY#694 and `docs/SOP_AGENT_ORCHESTRATION.md`.

- **Evidence-backed protocol completion (2026-10-17).** Session initialization
  requires reconciled linked and registered retained queues. Removed-worktree
  receipt storage remains part of admission. Unexpected compaction is a new
  recovery event, never retroactive checkpoint evidence. Independent assurance
  covers the final committed candidate and continuity; later edits invalidate
  it. Registered-session publication and new qualification require matching
  assurance. A tracked delivery plan supplies the conditional next action;
  validated completion evidence survives in the Git common directory after
  worktree cleanup. Missing evidence means unverified, not complete. See
  `docs/SOP_SEAM_CODEX_WORKFLOW.md` and HISTORY#687. These checks do not prove
  unreported client events or independently authenticate reviewer identity.
- **Workspace lifecycle (2026-10-17).** `AGENTS.md` Workspace Lifecycle owns
  the shared, all-agent creation and cleanup contract. Reuse a suitable checkout;
  extra worktrees need a concrete isolation or required exact-commit verification
  reason, one lowercase identity under the primary root's `.worktrees/`, and a
  recorded cleanup owner. Startup and closeout reconcile the primary-root
  `.seam/orchestration/cleanup-ledger.json`. Safe cleanup in the session's or
  operator's existing scope is required, without repeating approval. Preserve
  unique work and immutable evidence, verify recovery and reference resolution,
  and retain active or unresolved items with an owner, reason and review date.
  This is a procedural contract; automatic hook enforcement is not implemented.
- **PR lifecycle and merge completion (2026-10-16).** The operator requires
  stale proposals to be preserved and closed, concrete blockers to remain
  tracked, and approved ready work to reach a verified protected merge.
  Drafts count toward the one-active-PR limit. Exceptions must be exact-head,
  owned, expiring and backed by an open blocker issue in protected-main policy;
  candidate labels or prose cannot self-exempt. Git/API failures cannot become
  clean reports. Merge completion requires independent GitHub identity/check
  evidence, stored exact-state qualification and actual canonical checks on
  isolated resulting main. Local hooks must dispatch from the invoking worktree
  and reject stale unsupported hook sources. Source CI enforcement does not
  imply website CI credentials or deployment authorization.
- **Exhaustive branch recovery (2026-10-14).** The owner requires every
  remaining source and website branch inspected for useful missing work before
  retirement. Exact-tip, per-path and intermediate-commit dispositions and
  dependency/acceptance issues are maintained in
  [the branch plan](docs/roadmap/BRANCH_RECOVERY.md). Static audits do not qualify
  features. Recover useful slices against current main with witnessed tests;
  preserve authored plans verbatim with planned status. Never wholesale import
  stale chronology, obsolete licensing or rejected designs. Delete only after
  all useful work has main preservation or an explicit accountable disposition,
  exact live tip and PR/worktree checks; age or PR closure is insufficient.
- **Release-candidate membership and branch cleanup (2026-10-14).** The
  owner-authorized TestPyPI-first Suite candidate receives independent exact
  source/archive and installed-behavior review before its private-upload
  tripwire is removed. Production publication and hosted-product acceptance
  remain separate. `tools.release.verify_suite_manifest` checks exact source,
  staged bytes and archives without expanding permission; manifest provenance
  records a source base, explicit reviewed delta, and exact member hashes.
  Branch deletion requires main reachability or verified patch preservation
  and an unchanged live tip. A closed or merged PR label alone does not prove
  unique commits are disposable. See [release flow](docs/RELEASE_FLOW.md).
  SessionEnd classification excludes plain Markdown/reStructuredText from
  runtime TDD even under executable prefixes; actual code/scripts stay governed.
  Immutable earlier requests retain their original stricter classification and
  verdict, with no executable omissions admitted (HISTORY#668).
- The local documentation safeguard candidate derives command metadata from
  the actual CLI factory and shared link definitions from
  `tools/docs/reference_config.json`. `tools.docs.sync_references --check`
  rejects stale outputs and pending authored-prose reviews; `--update`
  regenerates only registered references. Source revision hashes describe the
  catalog's named scope, not runtime or release qualification. Licensing and
  notice texts are excluded from automated rewriting. See
  `docs/DOCUMENTATION_SAFEGUARDS.md`; this does not complete the full audit,
  change license terms or establish a live website deployment.
- **The SEAM spec is the governing contract.** `SEAM_SPEC_V0.1.md` (the four-layer
  RAW/IR/PACK/LENS model, the north star "maximum durable intelligence per token",
  the loss model RAW=phrasing/IR=meaning/PACK=utility, the NL<->IR<->PACK<->NL
  translation directions, the symbol-table improvement loop, and the compression
  metrics `cr/rr/sr/pr/tr/qr` with the §24 "denser only when recovery is proven"
  promotion rule) together with `docs/MIRL_V1.md` (the Readable Lossless
  Compression Contract, MIRL record kinds/fields, RC/1, HS/1, the PACK
  Exact/Context/Narrative contracts) define what SEAM IS. Every change to SEAM
  product behavior is measured against them. Agents MUST read the spec before
  redesigning, "improving", or declaring a component broken (AGENTS.md Session
  Start item 7). A component is only "broken" if it fails the contract it is
  actually supposed to satisfy — e.g. RC/1's contract is lossless + directly
  queryable + exact rebuild (NOT token reduction; token reduction lives in PACK,
  the symbol loop, and the Track J codec); the former overfit `compile_nl` stub
  genuinely violated the §3.2 compiler responsibilities + §8 recoverable-meaning
  contract (fixed by the HISTORY#308 deterministic floor and unified into one
  faithful pipeline at #311; the rich S-P-O extractor is Stage 4). New fidelity
  or metric harnesses align to the spec's own metrics (§22/§24), not invented
  ad-hoc properties. This decision exists because the spec was historically
  absent from the mandatory read order, which let implementations drift from the
  design (the overfit `compile_nl` stub being the clearest case).
- `Canticle-AI-Research/Seam` is the canonical development repository and is
  reported public by GitHub at the HISTORY#634 baseline. The legacy
  `BlackhatShiftey/Seam` coordinate appears in older metadata; use the canonical
  organization coordinate for new documentation. Visibility does not change
  license terms or establish artifact eligibility. Current release constraints
  are routed through `docs/status/packaging-licensing.md`. MIRL's
  authored specification, source, schemas as expressed,
  documentation, examples, tests, diagrams, and related implementation
  material are copyrighted Reserved Materials under `LICENSE`. HS/1's authored
  specification, container expression, visual designs, codecs, surface
  library, source, docs, tests, and related implementation material are
  separately named copyrighted Reserved Materials under the same terms.
- **Suite licensing (HISTORY#665).** The recorded owner decision is proprietary
  personal, noncommercial self-hosting under `LICENSE` section 7B and
  `LICENSES/SEAM-Suite-Personal.txt`. The accompanying path/SHA-256 manifest
  names exact authorized implementation versions. Embedded MIRL/HS/1 may run
  as needed to operate that Suite; independent reuse and redistribution remain
  reserved. Business, employment, client and organizational use need a separate
  written agreement. The private paid SDK is excluded. Section 7A preserves
  qualifying earlier Distributed Runtime grants and their change-license
  provisions; new file versions do not automatically inherit them. Historical
  license files remain unchanged and are outside this first-launch task. Manifest
  changes require exact artifact inspection and review; publication remains a
  separate gate. See `docs/audits/2026-10-14-licensing-reconciliation.md`.
- `BlackhatShiftey/Seam_Runtime` is a frozen legacy Apache-2.0 release. Exact
  versions already published there retain Apache-2.0 and cannot be clawed
  back; later private versions and new MIRL or HS/1 material do not inherit that
  license. Its public `main` head at the freeze was
  `0f4b40aab7fda643ce776e597f0b430faa465ca8` (dated legacy-coordinate
  provenance recovered on 2026-10-02, not the current Suite publication target).
  The required Apache text is
  preserved at `LICENSES/Apache-2.0.txt` for unchanged legacy material
  incorporated into later private distributions.
- The private-to-public mirror is gone, not merely disabled: `sync_public_mirror.py`
  was removed with the rest of the split tooling. `verify_public_safe.py` and its
  `public_manifest.py` path classifier are RETAINED as a secret and
  reserved-material push gate — kept because a `seam.db` snapshot once leaked into
  another repository's history (HISTORY#344), independent of any distribution
  model. The pre-push hook still refuses the legacy public remote. Any future
  public client/SDK is a separate ground-up artifact with its own boundary,
  license review, and written owner approval; do not reconstruct the old mirror.
- The operator-approved public integration surface is the separately authored
  Apache-2.0 `seam-client` package under `BlackhatShiftey/Seam_Runtime/sdk`.
  It may contain HTTP transport, typed public models, sync/async clients, and
  framework-neutral agent-memory hooks. It must not import, package, copy, or
  expose private runtime modules, MIRL/HS/1 implementation, storage, retrieval,
  graph, PACK, surface, or benchmark internals.
- The stable public server boundary is `/v1/health`, `/v1/memories`,
  `/v1/memories/recall`, `/v1/context`, and the opaque
  `/v1/agent/turns/{begin,actions,complete,fail}` lifecycle. Public stateful
  calls use the existing bearer-token guard. Public namespaces are mapped
  under an SDK-only prefix with optional hashed session partitions, and
  responses use opaque receipts/IDs plus user-facing text rather than private
  record shapes. Published Track S S6 adds
  `/v1/memories/correct`, `/v1/memories/delete`, and an optional in-process principal resolver. In
  principal mode, the subject derives the internal tenant/namespace boundary
  and legacy private data routes return 404; token-only mode remains a trusted
  single-user gate and is not tenancy. Agent-turn routes preserve reasoned
  retrieval, decision, verification, terminal outcome, and accepted-turn
  ingest through the existing runtime while exposing only bounded text and
  opaque handles. The service derives evidence and passed checks server-side,
  stores tool-result hash/length rather than raw output in the reasoning graph,
  rejects cross-boundary handles with content-free 404, and never ingests a
  failed turn. They are additive server routes; their presence does not change
  the frozen legacy repository or grant distribution rights to private code.
  The route implementation is protected-main source through PR #231 at merge
  `9d29c24`; that fact does not claim a compatible hosted deployment.
- Public memory admission is an explicit server-recorded decision. Agent-turn
  completion accepts `admit`, `reject`, or `review`; only `admit` compiles
  durable memory, while absent admission retains legacy auto-admit compatibility.
  Workspace and project join principal/namespace/scope/session in the hashed
  boundary. Correction is additive: it persists a replacement and
  `supersedes` relation before applying the existing auditable soft-delete to
  the old record. `current` retrieval excludes retired records; `history`
  retrieval can show their status but never republishes a mutable handle.
- Canonical lifecycle state and ordinary-read eligibility are distinct from
  retention. `load_ir` remains the retained-history seam. Ordinary Product Core
  reads recursively exclude records in a non-current lifecycle status and any
  record whose canonical support is ineligible. Explicit `history` views may
  read retained lifecycle state, but current retrieval, trace, memory/decompile,
  PACK, current/history graph-product surfaces, identity metadata, and reusable
  derived vectors fail closed. Lifecycle apply rebuilds current graph products
  from surviving facts inside the canonical delete transaction. Node-vector
  invalidation removes only deleted or render-changed sources, preserving an
  unchanged shared endpoint and reprojecting changed survivors. A hard-deleted
  endpoint may leave a revalidated identity `conflict` visible as durable audit
  state; any endpoint still present with a non-current status hides the merge.
  Soft deletion does not imply Physical Erasure, which remains a separate
  explicit contract.
- A bound SQLite read snapshot exposes a guarded connection/cursor facade, not
  the owner-managed raw pooled connection. SQLite `query_only` mode and the
  authorizer jointly reject writes, transaction/savepoint control, connection
  close or authorizer replacement, BLOB mutation, deserialize, mutating
  PRAGMAs, ATTACH/DETACH, temp/vtable mutation, and equivalent end-state
  controls. The snapshot owner alone removes those guards, rolls back the read
  transaction, restores the prior query-only/isolation settings, and returns
  the physical connection to the pool. A rejected nested write or control
  attempt therefore cannot advance, terminate, or reconfigure later reads in
  the request.
- External research acquisition belongs behind SEAM's canonical ingestion
  boundary. Source adapters are deterministic, CLI-first where an official CLI
  exists, and provenance-complete; they do not run agents or create a second
  memory store. Ghost owns research orchestration and source-selection reasons,
  while SEAM owns immutable manifests, normalized RAW/MIRL, lifecycle, and
  retrieval. MCP is an authorized fallback only when required utility cannot be
  reproduced through the provider's CLI or official non-MCP API. See planned
  Track V and `HISTORY#612`; this is an architecture decision, not implemented
  acquisition behavior.
- Private contributions use the proprietary contribution grant in
  `LICENSE`/`CONTRIBUTING.md` unless a separate signed agreement controls.
- **Private paid SDK boundary (HISTORY#635).** SEAM SDK is a private artifact
  with access for paying users. Keep it distinct from the public HTTP client
  and from the runtime-local adapter; do not infer public SDK publication or
  automatic Suite inclusion. Existing license texts are unchanged. The L1
  packet records candidate membership, compatibility evidence, and unresolved
  customer delivery/source ownership work.
- PRODUCT DIRECTION (HISTORY#642). SEAM Suite (`seam-suite`) is the self-hosted
  operator product; SEAM Client is the paid hosted API with its all-in-one
  WebUI. The existing `seam-client` Python wheel remains its separate HTTP
  transport client. `seam-sdk` remains the private SDK for paying users. `docs/PRODUCTS.md` owns these definitions. The former prohibition on
  reconsidering product shape is superseded by the operator's launch direction
  at HISTORY#634. Existing runtime invariants and artifact boundaries still
  apply; a product decision does not silently change package contents.
- CURRENT BUILD. The root `pyproject.toml` still defines the `seam-suite`
  2.4.1rc1 candidate, containing the reviewed Suite runtime and readable
  MIRL/HS/1 source. Independent membership/installed-package review now supports
  the owner-authorized TestPyPI candidate and its metadata tripwire removal.
  Preserve the exact manifest, artifact/secret gates, publisher qualification
  and downloaded-install verification. Current release requirements live in
  `docs/status/packaging-licensing.md`; none are published by this decision.
- RETIRED IMPLEMENTATIONS. The compiled self-host build, `public_pkg/` shim,
  and mirror tooling were removed. Do not restore them as an incidental naming
  fix. Design the Suite boundary explicitly from current requirements. Legacy
  releases remain historical artifacts with their own attached terms; inspect
  their exact metadata and contents when preparing migration.
- GitHub Issues are the coordination intake, not a replacement for SEAM's
  status/history authorities. Blank issues are disabled. Structured forms own
  bugs, features, research/benchmark tasks, and private-runtime release
  proposals; sensitive security findings route to private advisories. Issue
  closure, labels, and milestones do not by themselves prove implementation,
  qualification, publication, or deployment.
- TEST REGISTRY FIRST (HISTORY#642). Validate an eligible Suite candidate on
  TestPyPI before any production PyPI publication. TestPyPI is public, not a
  private artifact store; never upload the private paid SDK there. Existing
  releases remain intact. A new name or registry does not waive exact
  artifact membership, notices, scans, or publication authorization.
- RELEASE AUTOMATION. `package-release.yml` prepares reviewed root artifacts
  and a GitHub draft; `publish-private-release.yml` performs the separate
  operator-gated publication. Preserve their exact-head, artifact, digest,
  and publisher controls. Neither workflow's historical name proves private
  visibility. Reconcile destination visibility, artifact membership, and live
  environment protections in L1 before dispatch. The root build has no production
  PyPI upload job. `publish-testpypi.yml` is a separate explicit main-only Suite
  test-registry publisher using the `TEST_PYPI` Actions secret. It binds the
  current protected-main SHA, exact wheel/sdist membership and receipt digest,
  checks public file hashes, and tests freshly downloaded installations.
  Test-registry authority does not authorize production or private-SDK publication.
  See HISTORY#676 and `docs/TESTPYPI.md`.
- EXISTING DISTRIBUTIONS. GitHub lists release `v2.4.0`, and PyPI reports
  legacy `seam-runtime` 1.3.1, `seam-self-host` 1.1.2, and `seam-client` 2.0.0
  metadata at HISTORY#634. Current installability, exact contents, ownership,
  and migration behavior require their own checks; older clean-install results
  are not fresh qualification. The separate `Seam_SDK` repository is the local
  SDK integration candidate, not the public HTTP client.
- Security-sensitive reports should be handled privately through `SECURITY.md`;
  do not disclose private data, credential material, customer data, or exploit
  details in public issues.
- `docs/PROTECTION_MODEL.md` is historical design input about the retired
  split. Current product and release decisions route through `docs/PRODUCTS.md`
  and `docs/status/packaging-licensing.md`; license files govern rights.
- Protection changes must not silently alter runtime behavior, CLI commands,
  installer behavior, dashboard behavior, API behavior, benchmark behavior, or
  history tooling. Package and release metadata must identify the exact
  artifact and its controlling terms.
- SQLite is canonical source of truth.
- Supported file-backed `SQLiteStore` instances hold a shared, cross-process
  lease for the full store lifetime. Byte-replacing maintenance acquires the
  corresponding exclusive lease without waiting and refuses while any
  supported store is live. Restore validates the backup before touching the
  target, checkpoints recognized WAL state, quarantines remaining legacy
  sidecars before the database replacement commit point, fsyncs the replacement
  boundary, and never attaches an old WAL or journal to restored bytes. Private,
  default-off restore failure seams name both pre-operation and completed-
  transition boundaries; the audit matrix requires every failure to reopen as
  the complete old logical state before replacement or complete backup logical
  state after replacement, with integrity and foreign keys valid. Rollback and
  cleanup continue after secondary failures without masking the initiating
  exception. This
  lifetime lease is distinct from the transient writer lock used by ordinary
  persistence. A POSIX fork child must establish process-local lease registry
  state before opening its own store, and only the PID that acquired a lease
  may explicitly unlock it. See
  `docs/adr/0001-canonical-store-lifetime-lease.md`,
  `docs/SQLITE_MIGRATIONS.md`, HISTORY#620, and HISTORY#621.
- Canonical SQLite and every initialized durable projection are governed by
  the central `seam_runtime.migrations` spine at schema version 2. Read-only
  preflight refuses unknown/newer schema identities, projection registries, or
  knowledge-graph markers before writable open. Supported upgrades run ordered
  transactional steps with `integrity_check` and `foreign_key_check`, retain a
  private pre-migration backup, and expose explicit atomic restore. Current
  stores never rerun idempotent DDL on ordinary open; missing registered tables
  are corruption, while pre-spine historical stores migrate explicitly. A
  projection version changes only through an exact, statically registered
  `from_version` -> `to_version` callable with explicit source/target table
  contracts, planned deterministically before writable open. One migration-
  owner connection selects and asserts SQLite exclusive locking before its
  first database access, reruns authoritative preflight under `BEGIN
  EXCLUSIVE`, and retains writer exclusion across the same-owner backup and
  every separately committed step. Each callable then runs under `BEGIN
  IMMEDIATE` through a narrow facade that cannot control its transaction or
  locking mode; compare-and-swap advances only its owned marker, and required-
  table, component-marker, integrity, and foreign-key gates pass before commit.
  A failed later step rolls back without losing earlier durable resume points.
  Missing, extra, cyclic, or unregistered projection states refuse before
  backup or mutation. The registered graph chain is exactly
  `knowledge-graph/4 -> /5 -> /6`: S3 rebuilds disposable topology from
  canonical MIRL and durable lifecycle/supersession truth while preserving the
  identity judgement ledger; S4 then applies closed typed-reference contracts
  and restores those same canonical exclusions and judgements. A failed
  downstream step leaves the durable `/5` checkpoint truthful and resumable.
  Core storage advances exactly `core-storage/1 -> /2` to persist typed IR-edge
  endpoints and `core-storage/2 -> /3` for the append-only improvement-
  experiment ledger. Published S6 adds the registered `core-storage/3 -> /4`
  indexed public-memory-handle projection. Both S4 rebuilds consume canonical
  records in bounded batches;
  edge-type checks use at most 900 SQLite variables rather than one query per
  edge. A registry-less central-v0 store at exact `core-storage/1` plus KG/4 is
  the only supported pre-spine projection bootstrap: it runs the registered
  `/4 -> /5 -> /6` graph chain inside the central bootstrap transaction. A
  projection registry without the central migration registry is an ambiguous
  hybrid and refuses read-only. Current stores fail closed if a contributor
  loses its canonical source or edge, a canonical payload loses a required
  endpoint, or a required/list position has the wrong container or member
  shape. Reserved virtual-reference metadata is validated unconditionally.
  Hard deletes refuse atomically when a surviving canonical record still
  requires the target; optional survivors are reprojected as literal or
  explicitly virtual instead of retaining stale canonical topology. Ordinary
  writes and deletes refresh RAW/episode PROV attribution deterministically,
  and explicit facet values outrank generated fallbacks. A runtime vector-
  projection failure restores canonical, graph, and vector state together with
  content-free diagnostics. Rebuilds remove derived orphan vectors and keep
  identifier diagnostics content-free.
  See `docs/SQLITE_MIGRATIONS.md`, HISTORY#522, HISTORY#526, HISTORY#529, and
  HISTORY#530.
- RETRIEVAL HAS ONE ENGINE as an architectural invariant.
  `RetrievalOrchestrator` is the canonical SQL/vector/graph/temporal owner for
  the full runtime, and `SeamRuntime.retrieve()` is its local entry point. The
  longstanding `search_ir()` method is retained only as a compatibility
  result-shape adapter and must not become a second live scorer. CLI, MCP,
  REST, opaque `/v1`, dashboard, SDK, LoCoMo, self-improvement probes, and HS/1
  MIRL queries must reach that same engine. RAW inclusion, namespace/scope,
  lens metadata, explicit temporal window/reference, applied graph seeding
  policy, current-state filtering, and evidence closure must cross the same
  boundary. All SQLite-backed legs and visibility checks for one retrieval
  request must observe one committed read snapshot; routing connections through
  a pool without that snapshot contract is insufficient. This architecture is
  not authorization to change ranked behavior. Current scoped evidence and the
  remaining full-corpus/category non-regression promotion gate live in
  [retrieval status](docs/status/retrieval.md). HISTORY#503 remains immutable
  historical evidence, but its earlier premise does not override that current
  status. Preserve the legacy RAW/BM25/weighted ranking semantics inside the
  orchestrator as the versioned behavioral baseline until the recorded
  promotion gate is satisfied. Quickstart parity is insufficient.
  Component-level representation evals may still call the pure `search_batch`
  scorer as a named comparison track, but it is not a live runtime path. See
  HISTORY#502 and HISTORY#503.
- SEAM's knowledge graph is a self-building, versioned SQLite projection of
  canonical MIRL, not a manually authored or browser-generated topology.
  `knowledge_nodes`, `knowledge_edges`, and `knowledge_episodes` preserve typed
  semantics, agent/source provenance, confidence/status, and temporal validity;
  every `SQLiteStore.persist_ir` write maintains the projection atomically.
  Entity reconciliation is read-before-write, so the shared persistence helper
  acquires `BEGIN IMMEDIATE` before reading canonical identities unless its
  caller already owns a transaction; concurrent ingests cannot mint divergent
  canonical entities from the same stale snapshot. Malformed or timezone-
  incomparable validity timestamps warn without logging their contents and
  fail toward expired/stale, never lexicographic established knowledge.
  Ordinary store open refuses missing, stale, or newer projection markers
  before graph DDL or reprojection; historical upgrades belong to an explicit,
  transactional migration workflow rather than implicit open-time backfill.
  The exact `knowledge-graph/4` -> `/5` transition atomically rebuilds only
  disposable topology from canonical MIRL, MIRL lifecycle status, and durable
  `document_status` supersession. It preserves and revalidates the separate
  identity-merge judgement ledger, refuses invalid canonical document
  identifiers without logging their contents, and leaves relevant table hashes
  unchanged on failed or unsupported rebuilds. RAW/MIRL remain the truth,
  graph retrieval and the dashboard consume the same projection. Graph hits
  reached by traversal expose deterministic edge/episode backtraces and may
  select the same current, full-history, or point-in-time validity view as the
  dashboard; inactive claims remain available only through those explicit
  history views. See
  `docs/KNOWLEDGE_GRAPH.md`, HISTORY#402, and HISTORY#529.
- Graph identity lookup is a scoped, rebuildable projection, not inference from
  assertion/source labels. `knowledge_node_terms` indexes canonical entity
  names, explicit aliases, symbols, agents, and short concept literals with
  source-record provenance; sentence-like values stay out. Extracted entities
  carry compile provenance to their RAW episode, and graph-to-source agreement
  uses one-to-one concept/query-term matching over semantic-edge and episode-
  mention paths. Track R's graph-first G1-G7 contract lives in
  `docs/roadmap/GRAPH_MEMORY_MATURITY.md`; benchmarks qualify completed graph
  stages but do not gate construction of missing graph substrate. See
  HISTORY#454.
- Track S S7 is published through PR #226 at protected merge `3385343`. The
  compiler accumulates each observed mention's exact proposition
  SPAN; scoped canonicalization merges repeat evidence while explicit identity
  keys keep same-name people separate. Temporal/cardinality reconciliation,
  concurrent replay, as-of intervals, cross-boundary REL refusal, and closed
  predicate admission now have provider-free counterexamples. A retrieved-ENT
  fixture resolves 5/5 entities through complete exact SPAN-to-RAW chains.
  Historical native LoCoMo ENT coverage remains 0.0000; native corpus
  freeze/review and scorer promotion remain S9. S8 is already protected through
  PR #254 at `2f9a96b9bbc1015bb8057e01793e42cec95034af`; do not restart it
  from an obsolete S8-next handoff. Current scoped evidence and remaining
  boundaries live in [retrieval status](docs/status/retrieval.md). See
  HISTORY#602–604 and HISTORY#641.
- The deep knowledge ontology is a conservative 5W1H+Then lens over MIRL, not a
  parallel truth store. Explicit facets and already-present MIRL fields may
  project `who`, `what`, `when`, `where`, `why`, `how`, and `then`; missing
  facets are never invented. Graph provenance edges aggregate contributors by
  episode/node pair so the API has stable unique edge IDs without losing the
  contributing record list. See HISTORY#403.
- G4 graph products are an append-only, rebuildable projection over the current
  trust-gated knowledge graph, never a second truth store. Entity summaries,
  connected-community summaries, and multi-episode observations are versioned
  by stable key. Identical source fingerprints reuse the prior complete
  snapshot; changed or empty eligible inputs append a new immutable boundary
  snapshot so stale derived text cannot remain current. Every rendered sentence
  carries exact supporting MIRL record and active episode IDs, and only current
  `supported` or `verified` same-namespace/scope facts may contribute text.
- T1 temporal decisions use `seam_runtime.temporal` as their single comparison
  policy. `Z`/`z`, numeric offsets, and naive values interpreted as UTC resolve
  to one UTC-naive instant key. Missing or blank interval bounds remain open;
  invalid nonblank values cannot establish visibility, recency, supersession,
  or temporal retrieval. SQLite graph predicates use the same deterministic
  Python policy through a connection-lifecycle UDF. Canonical MIRL timestamp
  text is not rewritten; derived graph/context metadata may use canonical UTC
  keys. T1 is protected-main source through PR #243 at merge `72fbaa1`. See
  HISTORY#627 and HISTORY#628.
- G1 trust demotion is evidence-gated. A contradiction or refutation relation
  participates only when its source node, relation, source episode, and edge
  episode are visible at the same time and namespace/scope boundary. A bare
  contradicted status without independent evidence remains unverified, not
  refuted. Every trust result exposes exact episode, graph-edge, and canonical
  record IDs for used and ignored inputs, and every returned graph edge has two
  returned endpoints. Repeated reasoning-pattern outcomes are idempotent by
  success state plus outcome ID; genuinely conflicting outcomes append to the
  guarded `reasoning-pattern-schema/2` disagreement ledger and remain visible
  in pattern trust statistics. G1 is protected-main source through PR #244 at
  merge `e8ff231`. See HISTORY#628 and HISTORY#629.
- R1 retrieval policy resolves once. Positive persisted `search_top_k` and
  `context_budget` values load fail-closed with logged rejection while staying
  outside self-improvement proposal flags. The SQL leg admits a non-lexical
  tail at score `0.80` only when the query explicitly authors both `ns:` and
  `scope:`; runtime tenant boundaries remain isolation-only, and graph seed
  acquisition requires lexical evidence or structured score `1.00`. Component
  and orchestrator RRF both use one-based rank plus record-ID ties. Graph
  semantic seeding resolves from the same applied flags across runtime, MCP,
  SDK, and compatibility paths, then becomes an explicit boolean in the plan.
  `legacy-weighted/1` remains the versioned compatibility adapter until S9
  Promotion evidence changes it. R1 is protected-main source through PR #245
  at merge `f8c3349`; exact-main CI, external-memory, and CodeQL workflows are
  green. The available ignored orchestration ledger does not retain a
  pre-merge R1 receipt, so HISTORY#630 records the bounded post-merge
  requalification rather than asserting retroactive process proof. See
  HISTORY#629 and HISTORY#630.
- G5 context assembly is a disposable `context-assembly/2` PACK over current
  canonical facts/entities/episodes and G4 products. Every item retains exact
  record and episode backtraces; derived items also retain their product ID.
  Task/trust/time ordering, naive-as-UTC admission, canonical UTC serialization,
  whole-item truncation, exact token accounting, and the grounded-fact
  reservation are deterministic. Context never becomes a second truth store.
- G6 lifecycle is append-only audit around canonical MIRL, not hard deletion of
  truth. A scoped delete validates every target against one namespace/scope,
  requires exact caller-supplied internal boundary ownership, marks canonical
  rows `deleted_soft`,
  retains prior content for audit, and removes only disposable graph/vector/
  projection rows. Cross-store vector cleanup uses a committed
  `cleanup_pending` outbox: external failure remains recoverable and caller-owned
  transactions fail closed before external mutation. Current retrieval filters
  lifecycle-excluded records before graph seeding, and G5 revalidates every G4
  support before packing. Batch ingest is idempotency-keyed, records item
  progress, and resumes after interruption without duplicating canonical rows.
  Raw batch text is digest-bound in a tenant-authorized transient table and
  purged on completion; it is never copied into append-only lifecycle JSON.
  A pending vector-index intent never outranks later canonical lifecycle truth:
  replay acknowledges intents for missing or `deleted_soft` records without
  indexing them. Internal tenant-id/prefix validation alone is not
  authenticated principal binding. Published Track S S6 binds
  the resolved in-process principal to that existing lifecycle boundary and
  resolves generation-bound opaque delete handles through an exact indexed
  projection; it does not add a second deletion state machine.
- Assertion trust is evidence-gated and fail-closed. Claim/relation/event/state
  records enter `/chat` and `/chat/stream` asserted memory only when current and
  `supported` or `verified` inside the requested namespace and scope. Model or
  agent output is provenance, not independent evidence. Contested, unverified,
  refuted, stale, superseded, unknown, and cross-boundary records remain visible
  in graph/history exploration but are excluded from answer context.
- Structured workspace runs/events are append-only operational telemetry, not
  canonical MIRL. The schema allowlists event payload fields and strips unknown,
  credential-shaped, hidden-chain-of-thought, raw-activation, and tensor data.
  POST-backed SSE and replay share stable event IDs and per-run sequence order;
  every stream has exactly one completion/failure terminal event.
- The reasoning graph is an append-only public justification plane anchored to
  `workspace_run`, parallel to the canonical MIRL-backed knowledge graph. It
  stores only typed summaries, relationships, status history, and exact scoped
  knowledge/evidence references; it never stores hidden chain-of-thought or raw
  model internals and never promotes itself into MIRL. R2 retrieval decisions
  use fixed typed columns plus a bounded content-free candidate ledger (record
  IDs, boundary/content fingerprints, scores, and reason codes), enforce the
  insertion-time run/namespace/scope boundary in SQLite, detect later evidence
  drift, and pin planner/fusion, semantic-adapter/model identities, and the
  selected graph time view; raw record/provider payloads are forbidden. The
  local Python SDK is the stable integration boundary; CLI, REST, MCP, and
  framework adapters should wrap that contract rather than depend on SQLite
  tables. SDK semantic graph seeding is an explicit opt-in over the legacy
  orchestrator default and does not establish a full G3 quality/scale claim.
  R3 verification records are likewise append-only and content-free:
  controlled check identity/verdict, bounded public summary, exact scoped
  evidence references, and a hash/byte length instead of raw tool output.
  Retries form one immutable linear chain. Only current same-run passed checks
  may atomically support a verified outcome; failed and superseded attempts
  remain visible, and no verification path promotes itself into MIRL.
  R4 distills every verified accepted outcome into an append-only structural
  recipe containing only public node kinds, controlled operations, edge
  relations, and check kinds. Same-boundary task/operation retrieval requires
  fresh current verification, knowledge, and exact MIRL-fingerprint provenance.
  Explicit reuse followed by a verified outcome strengthens future ranking;
  explicit failure weakens it. Recipes never copy summaries, conclusions, raw
  tool output, provider payloads, or hidden reasoning, and never promote
  themselves into MIRL.
  R5 is the only explicit reviewed bridge from one verified accepted outcome
  into a proposed canonical claim. Proposals bind current verification IDs,
  knowledge references, and exact MIRL evidence fingerprints to a bounded CLM
  payload. A separate human or policy review may approve or reject, but only a
  later explicit Store/SDK application rechecks eligibility and atomically
  persists both the exact assertion and its application fingerprint. Nothing
  auto-applies. Reversal requires the exact assertion fingerprint still to be
  present and appends an immutable reversal plus a MIRL `supersedes` relation;
  it never deletes or rewrites the assertion, reasoning outcome, reviews, or
  evidence.
  R6/G7 qualification uses frozen, versioned adapter and manifest contracts.
  Native and event-only results remain separate from matched Mem0/Zep lanes.
  External lanes may carry only `NOT_RUN`/`BLOCKED`, exact paid commands, zero
  provider calls, and null scores until explicit operator approval and required
  credentials exist. Provider-free results cannot be republished as competitor
  results. Native/event-only comparisons use identical context and result
  budgets; the current corrected provider-free result is parity, not an
  incremental graph-value claim.
  LoCoMo remains a memory-quality and regression floor; by itself it cannot
  establish graph-caused lift or top-level graph/reasoning performance. Public
  top-level claims require the matched causal arms, fixed budgets, per-case
  evidence, quality/latency/cost accounting, and R3 admission across the
  multi-benchmark portfolio defined in
  `docs/audits/2026-08-18-graph-benchmark-readiness-research.md`, followed by
  one independent R4 reproduction. Vendor or paper scores remain attributed
  context until reproduced under that contract.
  See `docs/REASONING_GRAPH.md`.
- Cross-leg retrieval fusion uses the fixed, versioned
  `reciprocal-rank-fusion/2` contract. Each SQL, record-vector, graph-node,
  traversal-graph, or Chroma leg deduplicates records by best raw score, ranks
  within its own score domain by raw score then record ID, contributes
  `1 / (60 + rank)`, and sums those comparable values. Raw leg magnitudes
  remain in the live trace; new R2 decisions persist the policy fingerprint and
  legal rank-derived contributions. Qualification covers structured,
  bounded-hop, historical, and semantic-seeded mixed shapes on a synthetic
  2,048-node graph plus a pinned LoCoMo development/holdout selector gate using
  complete versioned graph-node vectors and explicit `graph_node` traces.
  `rrf_k` must be a positive integer before fusion, and every equal-score or
  equal-fusion boundary resolves by stable record ID so SQLite row rewrites do
  not change budgeted output.
  See `docs/REASONING_GRAPH.md` and HISTORY#467.
- J-lens capability claims are honest and opt-in. The default is structured
  workspace only, with no bundled weights, network access, downloads, or raw
  activation persistence. A genuine J-lens requires activation-capable local
  model access or an authenticated remote worker plus verified model/revision
  and model/lens artifact hashes. Hosted-provider traces are never relabeled as
  J-Space. Remote workers require operator host allowlisting and exact IP pins;
  credentials/artifacts remain outside the repository.
- The H2 improvement loop is a strict propose-and-approve ratchet. It can derive
  free probes from the live graph and writes proposals into the existing H2
  store, but aggregate/category/integrity/trust/temporal/provenance/holdout gates
  must all pass with evidence. Any failure or missing/malformed gate records an
  append-only rejection; a full pass remains pending until explicit approval,
  and `auto_approve` cannot bypass that boundary. The apply path admits only an
  approved, non-violating proposal with a passing stored ratchet. Only
  graph-aware scorers may propose the bounded graph semantic-seed/score-floor
  levers. Once approved and applied, those flags change later knowledge-graph
  behavior across SDK, CLI, MCP, REST, and internal runtime surfaces; the
  existing revert path restores the prior policy.
- Every default H2 cycle must create a durable `improvement-experiment/1`
  record before baseline scoring. Its immutable definition hash commits to the
  lane, method, baseline, evaluator, dataset, candidate space, budget, code, and
  definition metadata; append-only chained events retain the baseline, every
  completed candidate (including losses), proposal linkage, terminal outcome,
  and content-free failures. Experiment success is evidence, never application
  authority: counterfactual candidates cannot mutate applied flags, a passing
  strict ratchet remains pending, and permanent changes still require explicit
  operator approval plus apply. The AutoResearch-style fixed-evaluator/bounded-
  search pattern does not authorize arbitrary downloaded code or unrestricted
  source modification. See `docs/IMPROVEMENT_EXPERIMENTS.md`.
- Vector stores (SQLite vector index, Chroma, PgVector) are derived retrieval layers. The SQLite vector adapter is the DEFAULT backend; `chromadb` and `psycopg` (pgvector) are OPTIONAL extras (`seam-suite[chroma]`, `seam-suite[pgvector]`), never core dependencies. All Chroma imports are lazy (`ChromaSemanticAdapter._client` raises a clear error if chromadb is absent). chromadb 1.0.0-1.5.9 (the whole current 1.x line) carries an UNPATCHED critical advisory GHSA-f4j7-r4q5-qw2c (pre-auth code injection in the Chroma SERVER); SEAM uses only the embedded `PersistentClient` so the server/auth surface is not reachable, but chromadb is kept OPT-IN ONLY: not in core `dependencies`, not in `requirements.txt` (installer/bootstrap path), and not in `all-extras` - only in the explicit `chroma` extra. Do not reintroduce it to any default/convenience path (guarded by `tests/audit/test_chroma_optional.py`).
- Native SQLite and pgvector vector searches carry both namespace and scope into
  pre-top-K filtering; post-filtering remains a fail-closed defense. SQLite
  upgrades backfill both fields from canonical `ir_records`. Existing external
  pgvector rows created before the scope column must be resynced explicitly;
  their scope cannot be inferred safely inside the external vector table.
  Namespace/scope-only repair must update metadata without recomputing an
  unchanged embedding, including when the configured embedder is paid/remote.
- Vector search defaults to `exact`; `vector_search_mode="approximate"` or
  `SEAM_VECTOR_SEARCH_MODE=approximate` explicitly opts supported backends into
  ANN. Constructor selection wins over the environment and remains stable for
  that runtime. Injected adapters retain their declared policy. Public plans
  expose the actual backend mode; ranking policy remains independently selected
  and `legacy-weighted/1` remains the compatibility default.
  Exact search preserves original-vector cosine scores and smaller-record-ID
  ties across SQLite, pgvector and Chroma. Native indexes are projections;
  missing original-vector metadata requires explicit migration/reindex or
  synchronization, never search-time embedding repair. Approximate membership
  and quality require separate evidence. Chroma's supported persistent-client
  writes serialize by actual storage/tenant/database/collection identity before
  opening the canonical snapshot; arbitrary external writes and remote-service
  atomicity are outside this contract. See `tests/docs/r2-backend-parity.md`.
- Derived vector text is governed by the explicit
  `mirl-vector-text/2` contract. Generic records render in deterministic
  semantic field order with recursively sorted maps and stable list order;
  RAW content and grounded-CLM special rendering stay byte-identical.
  SQLite, pgvector, and Chroma search only current-version rows. Additive
  schema migration labels older rows v1 without embedding; operators must run
  an explicit full reindex (or explicit Chroma index sync) to upgrade them.
  Boundary-only repair never upgrades render versions or invokes embeddings.
- Document ingest status is canonical SQLite metadata. Source refs, source hashes, extraction status, index status, and deletion state belong in `document_status`, not only in derived vector stores.
- A public runtime ingest exposes one canonical `IngestOutcome`. MIRL records
  and graph projection, namespace/scope/source-bounded supersession, the active
  `document_status` row, and durable record-vector reconciliation intents
  commit under one `BEGIN IMMEDIATE` transaction. External record and node
  vectors remain derived: a projection failure leaves the committed document
  `pending`; replay indexes current records, deletes lifecycle-ineligible
  records, rebuilds node vectors, and only then atomically acknowledges every
  ingest-associated intent and advances the document to `indexed`. Preview
  (`persist=False`) is mutation-free. See HISTORY#622.
- Agent-facing retrieval should use progressive disclosure where possible: compact search/index results first, then full MIRL records by selected IDs.
- Default agent RAG should prefer `mix` retrieval only after benchmark validation; the supported retrieval modes are `vector`, `graph`, `hybrid`, and `mix`.
- Retrieval is ANSWERER-AWARE via named profiles in `RetrievalFlags` (`RETRIEVAL_PROFILES`, env `SEAM_RETRIEVAL_PROFILE`): `compact`=(top_k 100, context_budget 8000) for small/local answerers (tight context, dilution-averse) and `broad`=(300, 60000) for capable answerers (high coverage). The right retrieval knee is answerer-dependent — holdout-validated on LoCoMo cat1 (a capable answerer's broad knee +0.139 judged where the same broad context COLLAPSED a weak 3B answerer). `search_top_k` and `context_budget` are CONFIG knobs (env-driven, explicit vars override the preset). They are loop-tunable as candidate levers (`candidate_levers(profile_levers=True)`) ONLY when every scorer in the improvement loop is dilution-sensitive (`profile_safe`) — the free-LoCoMo answer-quality scorer (`PooledLocomoAnswerQualityScorer`, generated-answer `token_f1` via a local Ollama answerer) or the operator-gated paid judge — and NEVER under the `#290` self-probe or `#292` context_recall scorers, which a bigger budget mechanically inflates (the gaming hazard `#320`/`#328` originally avoided by excluding the knobs entirely; `#332`/Strand B re-admits them behind the `profile_safe` gate). `run_improvement_cycle` enables `profile_levers` iff every scorer reports `profile_safe`; `getattr(scorer, "profile_safe", False)` defaults unmarked scorers to unsafe. Default (no profile) is byte-identical to the prior baseline — both knobs `None` → call-site budget / prior 512 pack default. The profile flows through `load_retrieval_flags` so every surface (CLI/REST/MCP/dashboard/benchmark) inherits it, not just the benchmark.
- The canonical paid holdout path accepts `seam improve validate --profile {compact,broad}`. The named profile overlays only the candidate's `search_top_k` and `context_budget`, composes with explicit answer-policy `--flags` (or the loop's applied state), and never changes the stock baseline. A full 344-case operator-approved run at `99079f7` reproduced the prior broad-stack candidate exactly (`0.732558`) through this CLI path. This is an opt-in validation surface, not a default-ON decision for any runtime or policy.
- Agent ecosystem integrations should be thin wrappers over SEAM CLI/REST/MCP surfaces. Do not rewrite the Python runtime into Node just to fit Claude Code-style plugin ecosystems.
- Standard MCP stdio is the canonical agent-tool protocol for Gemini, Claude,
  Cursor, OpenCode, and future MCP clients: use `seam mcp stdio` or `seam-mcp`
  for JSON-RPC MCP discovery/calls. `seam mcp serve` remains only as the legacy
  JSON-lines bridge for older local wrappers.
- Agent clients that need the real pgvector adapter should launch MCP with
  `--ensure-pgvector`. That path starts the repo Docker Compose `pgvector`
  service, waits for container `seam-pgvector`, sets `SEAM_PGVECTOR_DSN` only
  in the MCP server process, and reads credentials only from ignored local env
  files such as `SEAM_LOCAL_ENV` or `~/OneDrive/Documents/SEAM/local/.env`.
- Lossless claims require exact reconstruction and integrity checks.
- SEAM compression must produce directly readable AI-native machine language as the primary artifact; opaque byte compression is only an optional reconstruction/integrity backing layer.
- A compressed SEAM artifact is not complete unless SEAM can answer detail questions from the compressed language without restoring the original source.
- Holographic surfaces are queryable visual containers for embedded MIRL or `SEAM-RC/1`; they are not a replacement for SQLite canonical truth and are not a claim of free compression.
- `seam surface compile` is the default source-to-surface operator flow: compile source text into MIRL, then encode MIRL into `SEAM-HS/1` with `rgb24` unless a denser mode is explicitly requested.
- Benchmark claims must be auditable (bundle hash, case hashes, fixture hashes, git SHA), diffed against a prior run, pass the benchmark gate, and stay separated from publish-only holdout runs.
- External memory benchmark claims require a non-stub judge plus passing BIL-2
  bundle verification before `validate_publication_readiness` can return
  publication-ready. Stub judge output is smoke-only even when it can be sealed
  with an explicit test override.
- GitHub PRs must keep no-paid benchmark integrity visible: CI runs a LoCoMo
  quickstart smoke with the stub judge, seals it as BIL-2 with the explicit
  stub override, verifies the bundle, and uploads the result/bundle/verify
  artifacts. CI also runs a real Chroma smoke through `chromadb`, `git diff
  --check`, and a non-printing secret/session URL scan. Paid answerer, judge,
  decomposer, or full LoCoMo runs remain operator-gated and must not be added
  to default PR CI.
- Local gate parity is asserted as an invariant, never as a syntactic shape. A
  gate may be enforced by `run_gate` (collects failures so one commit reports
  all of them) or by a bare `... || exit 1` scope block ahead of the
  merge/rebase early-exit (aborts immediately and still applies during merges,
  as `verify_agent_config` does). Parity tests must assert coverage, argument
  equivalence, relative order and abort-strength, so that strengthening a gate
  cannot read as removing one. See HISTORY#647.
- `tools.security.secret_scan` is the canonical repository credential and
  private-session scanner. CI scans the working tree; the private-origin
  pre-push hook scans every blob introduced by each pushed range, including
  added-then-deleted content. Oversized text fails closed unless an exact
  manifest-pinned repository dataset hash authorizes that one path.
- `pyproject.toml` `[tool.seam.dependency-contract]` is the checked authority
  for runtime dependency source, installer mirror, convenience-extra members,
  exclusions, and retired extras. `tools.ci.verify_dependency_contract` guards
  CI/install drift. `seam doctor` must require only the imports corresponding
  to that core runtime source; optional and excluded adapters such as Chroma may
  be reported as available or absent but must not fail a policy-compliant core
  install. Release lock and artifact hash proof remains an S10 gate.
- The self-improvement loop's paid judged validation tier
  (`benchmarks/external/locomo/judged_scorer.py` + `tools/h2/paid_validation.py`)
  is reachable ONLY via `seam improve validate --confirm-paid`. Without
  `--confirm-paid` the command is a zero-cost dry run (case/call-count estimate;
  no client constructed, no ingest). The judged scorer must never be added to
  the always-on improvement loop's scorer list, never auto-run by any agent, and
  every execution requires fresh explicit operator confirmation. It validates on
  the HOLDOUT split by default; the loop itself tunes on dev only and must never
  tune on holdout.
- GitHub `main` is protected by repository ruleset `Protect main (PR +
  hygiene gates)`: no bypass actors, no deletion, no non-fast-forward update,
  pull request required, and `repo-hygiene`, `chroma-real-smoke`, and
  `locomo-quickstart-bil2` required with strict latest-code status checks.
  Do not reintroduce direct-push bypass except as a time-boxed emergency
  with a follow-up HISTORY entry.
- On the single `seam-box` runner, the advisory `test-and-benchmark` job must
  depend on all five short Linux jobs so required merge feedback completes
  before the 20-30 minute suite can occupy the runner. Do not remove that
  ordering unless equivalent runner capacity or a stronger scheduling
  guarantee replaces it.
- `AGENTS.md` contains the cross-agent GitHub PR workflow: work through
  branches and draft PRs, isolate unrelated dirty files, keep PR bodies current,
  distinguish required checks from advisory matrix failures, and resolve stale
  PRs/branches as merged, closed, active, or concretely blocked instead of
  letting them accumulate.
- `docs/status/workspace.md` is the canonical current inventory for local
  worktrees, local/remote branch aliases, open or merged PR ownership, ignored
  artifacts, directly coupled sibling repositories, and overlap between
  workstreams. Before creating or reviving a branch/worktree, refresh its
  commands and match by purpose, PR, and commit so a differently named alias is
  not reimplemented as new work. The inventory is advisory and grants no
  deletion authority; ignored files and dirty companion-repository output
  require their own preserve/delete decision even when the SEAM tracked tree
  is clean.
- Benchmark evidence proves SEAM value but never grants trademark rights,
  implies endorsement, or grants access to private hosted, enterprise,
  customer-specific, or unreleased SEAM offerings.
- Compatibility CLI aliases are acceptable during naming transitions.
- Agent continuity is protocol-driven (`AGENTS.md`), not model-specific duplicate docs.
- Linux install has two supported flows: default `install_seam_linux.sh` creates
  global user command shims and persistent runtime state; `install_seam_linux.sh --dev`
  creates/reuses the repo-local Python `.venv`, handles the external-drive
  `lib64` venv fallback, installs Python dev dependencies, runs SEAM protocol
  verification. (It once also skipped `experimental/webui/`; that tree was
  removed in HISTORY#285 and the exclusion no longer refers to anything.)
- Cross-file duplication is disallowed; use pointer cards (`see HISTORY#NNN`).
- Tracked testing documentation belongs under `tests/docs/`. Disposable local
  test outputs belong under ignored `test_seam/<area>/` subdirectories
  (`test_seam/pgvector/` for `test_pgvector_*` artifacts). Do not leave ad-hoc
  test notes, `Test*` scratch files, or generated `test_*` artifacts in the
  repo root.

## AI-Native Compression Policy

- The compressed language is the working document for AI question answering.
- Direct readability is mandatory for documents, text, images, audio, and video: quotes, table cells, OCR spans, image regions, timestamps, transcript spans, and provenance must be represented in machine-readable records.
- Opaque payload formats such as SEAM-LX/1 may be retained for exact rebuilds and hash checks, but they must not be the only artifact used for semantic read/query workflows.
- Future compression interpreters and codecs must optimize intelligence per token while preserving exact detail access through MIRL or a successor SEAM machine language.
- SEAM-HS/1 may carry MIRL, RC/1, LX/1, or raw bytes in lossless PNG pixels. MIRL and RC/1 payloads are directly queryable from the surface; LX/1 payloads are verify/decode only until converted into a readable payload.
- The planned surface library stores `.seam.png` artifacts as addressable visual memory surfaces with SQLite metadata, hashes, verification state, and lookup fields. Queries should read embedded MIRL/RC payloads directly from the lossless image bytes in memory; PACK remains derived prompt-time context and must not become the raw image store.
- The private runtime repo stores source and metadata code for surface-library
  adapters, not generated operator/user `.seam.png` artifacts by default.
  Generated surface files stay operator-controlled unless explicitly promoted
  as repo-owned fixtures or documentation assets.

## Handoff Policy

- Default chronology: record state via `HISTORY.md` entries + `HISTORY_INDEX.md`.
- Canonical tracked recovery route: `docs/handoffs/INDEX.md` points to exactly
  one current handoff and records one linear, newest-first supersession chain.
  Every `docs/handoffs/*.md` document must be registered and declare
  `handoff_id`, `supersedes`, `handoff_status`, and `history`. A new handoff
  supersedes the current head; standalone dated files are not valid handoffs.
- `python -m tools.history.verify_handoffs` enforces path/history existence,
  metadata agreement, one root, no cycles or forks, one current/live head, and
  `latest`/table-order consistency. Every handoff is part of the authoritative
  temporal chain: the newer handoff must reference a strictly later HISTORY ID
  whose timestamp is not earlier than its predecessor's entry. The verifier
  enforces those ID and timestamp constraints across the complete registered
  chain, and it runs in local commit and CI gates.
- Session close writes one validated snapshot in `.seam/snapshots/`.
- `HISTORY_INDEX.md` and snapshots are derived artifacts; `HISTORY.md` is authoritative.
- The `handoff/archive` branch is reserved for PDF and handoff artifact publication, not primary runtime/source work.

## Temporal Continuity Policy

- Workspace consolidation recovery: follow the existing cleanup policy on
  `docs/worktree-cleanup-20261017` (commit `484a5600`) and its shared ledger;
  integration and provenance boundaries are recorded in HISTORY#697. Preserve
  immutable-bound roots while cleanup is suspended. A policy edit grants no
  deletion authority. Do not create a competing cleanup contract.

- Every material repo change must produce an append-only `HISTORY.md` entry, rebuilt `HISTORY_INDEX.md`, verified integrity, and one validated snapshot.
- History entries must preserve the temporal chain: previous state, new state, `supersedes` link when applicable, successes, failures, skipped verification, changed files, and unresolved next steps.
- HISTORY topic tags use the controlled vocabulary in `AGENTS.md`. Because
  `HISTORY.md` is immutable, a tag already present in a merged entry is retired
  or admitted by changing that vocabulary prospectively; agents never rewrite
  the old entry merely to normalize its routing metadata.
- Stable repo facts live here in `REPO_LEDGER.md`; detailed session chronology lives in `HISTORY.md`. Do not duplicate long prose across both files.
- Agents must update this ledger when changing stable repo policy, architecture, active/archive routing, runtime safety rules, durable operator workflows, benchmark publication rules, or cross-agent protocol.
- Agents must update `PROJECT_STATUS.md` when the current operating state or active focus changes.
- Model-specific guides such as `CLAUDE.md`, `GEMINI.md`, and `ANTIGRAVITY.md` must route back to `AGENTS.md` and must not create a competing protocol.
- Cross-agent commit gate: `tools/git-hooks/pre-commit` is the canonical pre-commit hook for this repo. It runs for every `git commit` regardless of who initiated it (Claude, Codex, Gemini, Aider, Cursor, OpenCode, human operator) because git itself enforces `.git/hooks/pre-commit`. The hook scope-blocks agent-local configuration through `tools.git.verify_agent_config`, then runs `verify_integrity`, `verify_routing`, `verify_handoffs`, `verify_continuity`, `verify_streams`, and `verify_wiki` against the SEAM continuity, streams, and documentation protocols; non-zero gate exits non-zero and blocks the commit. Operators install the hook into `.git/hooks/pre-commit` with `bash tools/git-hooks/install.sh`, which symlinks where supported and falls back to a copy with a `CANONICAL_SHA` marker on filesystems that do not support symlinks (exFAT, FAT32, some Windows configurations). `seam doctor` reports the gate state under `commit_gate` and the streams substrate state under `streams`, and tells the operator how to repair drift.
- The operator-approved exception is root `.claude/settings.json` containing
  only `autoMemoryDirectory: ~/.claude/memory-shared/seam`. The scope gate
  checks the exact staged regular-file blob; other keys, destinations,
  duplicate keys, symlinks and agent-local paths remain blocked. CI,
  closeout and Claude preflight run the same validator. Hooks and individual
  overrides belong in ignored `.claude/settings.local.json`. This pin shares
  Claude auto memory across updated Seam clones on one machine; the separate
  SDK has its own memory. See `docs/CLAUDE_MEMORY.md` for migration and limits.
- The only tracked OpenCode compatibility exception is the literal
  `OPENCODE_COMPAT_PATHS` set in `tools/git/verify_agent_config.py`. Those exact
  regular, nonexecutable, stage-zero files are optional project skill
  documents, not required configuration. Every other case-insensitive
  `.opencode`, `.claude`, or `.agents` directory component and every
  case-insensitive root `opencode.json` or `opencode.jsonc` name is rejected
  from the complete Git index, including when the staged diff is empty.
  Required `repo-hygiene`, closeout, Claude preflight, and the canonical commit
  hook all enforce the validator; local/CI parity tests preserve invocation
  scope, arguments, abort strength, and early hook placement.
- Legacy public-mirror freeze (HISTORY#467, superseding HISTORY#344/#355/#356
  as current policy): `tools/git-hooks/pre-push` unconditionally refuses any
  update to the `seam-runtime`/`Seam_Runtime` remote. The safety scanner
  explicitly blocks MIRL and HS/1 Reserved Materials and every private-by-default path,
  and `public_manifest.py` exposes no synced private paths. The former
  `sync_public_mirror.py` utility has been removed with the split-distribution
  tooling; do not recreate or substitute a private-to-public sync path.
  Pushes to private `origin` are unaffected. Do not bypass the freeze.
- The former curated-sync implementation and `public_seed/` content are removed,
  not an active release mechanism. A future public client/SDK must use a separate repository,
  dependency boundary, manifest, license, and review; it must not reuse or
  reactivate the whole-runtime mirror.
- Recorded-fact discrepancy audit is part of `verify_continuity`. Checkable facts written into active docs or the latest history entry must include enough scope to verify them later. The initial typed checks cover scoped pytest count claims, ambiguous hard-coded test totals, current handoff pointers, latest history refs that point at missing files, and same-scope test-count precedence drops (for example a later `150 passed` claim after an earlier same-scope `180 passed`). Future fact types should be added as extractors under `tools/history/recorded_fact_audit.py` so continuity catches disappearing data instead of relying on manual review.
- Context Streams substrate (Track H1 implemented and measured): `tools/streams/` provides generic stream tooling that generalizes the single-stream history protocol into a multi-stream substrate. Root `HISTORY.md` + `HISTORY_INDEX.md` remain canonical; `.seam/streams/history/log.md` + `index.md` are byte-equivalent derived mirrors via `tools/streams/history_adapter.py`. The `roadmap` stream is populated for every track in `ROADMAP.md` via `seam:item` markers (34 items as of HISTORY#171). New `experience` stream lives entirely under `.seam/streams/`. `roadmap/state.md` is the compact agent-facing status view; `.seam/cross_index.md` is the derived global temporal join with two-tier indexing (200-event hot zone plus `.seam/cross_index_archive/` chunks). `tools/streams/build_context_pack.py` is the stream-aware pack builder; for `--stream history` it delegates to the canonical history pack so output is byte-equivalent. `tools/streams/bloat_report.py` measures the H1 reduction under the canonical cl100k_base tokenizer: roadmap status reads drop 88.4 percent (ROADMAP.md to state.md), history map reads drop 89.5 percent (HISTORY.md to HISTORY_INDEX.md), and cross-stream recent reads drop 88.6 percent (HISTORY.md plus ROADMAP.md to cross_index.md). Earlier-cited 93.5/90.5/91.0 numbers used a word-count heuristic that overstated savings; see HISTORY#216 for the tokenizer unification. The `verify_streams` gate enforces parseability, history-mirror byte-equivalence, per-stream index consistency, and cross-index presence; it runs in the canonical pre-commit hook and the Claude preflight as a fourth gate. Path canonicality flip for `history` (root → `.seam/streams/history/`) is explicitly deferred to a separate later HISTORY entry per `docs/roadmap/CONTEXT_STREAMS.md` §9. AGENTS.md "Context Loop" describes the bounded session-start read protocol that uses `roadmap/state.md` instead of full `ROADMAP.md` and `cross_index.md` for cross-stream temporal queries.
- Claude Code defense-in-depth: ignored `.claude/settings.local.json` may wire `tools/claude/preflight_protocol.sh` (PreToolUse Bash hook) and `tools/claude/session_start_brief.sh` (SessionStart hook) so Claude Code reproduces the same verify chain before invoking git and prints the AGENTS.md read order on session start. Only the portable memory pin in `.claude/settings.json` is tracked; each Claude Code operator wires their own machine. The Claude hook is belt-and-suspenders to the canonical git hook; the git hook is the protocol enforcement, the Claude hook is the early warning. Equivalent wiring for Codex, Gemini, and other agents is open follow-up work tracked in HISTORY; the canonical git hook covers them today even without per-agent wiring.
- Codex-only root-supplied agent orchestration is governed by
  `docs/SOP_AGENT_ORCHESTRATION.md`. The root loads canonical startup context
  once and supplies schema-valid bounded packets to four logical domain roles:
  context, delivery, assurance, and release. Delegated agents take the
  `AGENTS.md` fast path, read only packet-listed context, and return
  `MISSING_CONTEXT` instead of surveying the repository. The maximum hierarchy
  is root to domain orchestrator to specialist; specialists cannot delegate,
  and root alone integrates, stages, updates continuity, manages the PR, and
  makes the final evidence-admission decision.
- Codex project `SessionEnd` queues an idempotent, fingerprint-anchored,
  verify-only request under ignored `.seam/orchestration/session-end/` state.
  It never reads transcripts, starts nested model sessions, runs closeout, or
  mutates history. The next root session must dispatch every pending request to
  the read-only release orchestrator before new writes. Requests remain pending
  until any strictly validated receipt is `QUALIFIED`; non-qualified verdicts
  and later content-addressed retry attempts are immutable evidence and are
  never overwritten. A `QUALIFIED` receipt for repaired exact state may
  explicitly supersede older requests across successor Codex sessions only
  when they share the same repository/worktree/branch lineage and already have
  validated non-qualified evidence; unreviewed, cross-lineage, or
  non-chronological supersession is rejected. Runtime paths without a complete
  recorded red-before-green cycle are `TDD_UNPROVEN`; passing tests do not
  upgrade that status.
- The Codex context guardian persists bounded checkpoints from 45% context
  usage, requests compaction at the next coherent milestone from 65%, and
  writes a successor handoff and requires stop at 82%. Two recorded
  compactions force handoff even below 82%. It records model lifecycle actions;
  it does not claim to compact the model context itself.
- DeepSeek parallel audit execution is documented in `docs/SOP_DEEPSEEK_PARALLEL_AUDIT_EXECUTION.md` (see HISTORY#205). That SOP is the durable handoff for asking DeepSeek to use its own parallel workers for SEAM debugging, systematic audit, verification, adversarial review, and merge-request preparation. Codex review/merge handling remains local and non-agentic unless the operator explicitly changes that constraint.
- Advisor/executor execution is documented in `docs/SOP_ADVISOR_EXECUTOR_LOOP.md`. Codex or true Claude Opus may act as Advisor for strategy, planning, review, and final approval; `claude-ds`/DeepSeek acts as bounded Executor for Advisor-authored task packets, must escalate uncertainty with `ADVISOR_ESCALATION`, and does not own commits, pushes, history closeout, architecture, or scope expansion unless explicitly delegated.

## Context Budget Policy

- Full continuity is preserved in append-only history, but normal startup must not load full history.
- `HISTORY_INDEX.md` is the compact route map; `.seam/snapshots/` are bounded handoff packs; `tools.history.build_context_pack` builds topic/latest/supersedes packs under an explicit token budget.
- `tools.history.verify_continuity` is the quality gate for history/index/snapshot freshness, supersedes validity, and session-link/secret hygiene.
- Prefer task-specific context packs over broad scans. If a pack is insufficient, add targeted topics, explicit entries, or refs instead of reading all of `HISTORY.md`.

## Data Routing Policy

- `tools/history/routing_manifest.json` defines logical branches for AI-searchable history such as `maintenance/docker`, `maintenance/pgvector`, `protocol/context`, and `protocol/security`.
- Route classifications are mutable, but route mutations must remain reconstructable through `HISTORY.md`, manifest lifecycle fields, and stable topic ledgers under `docs/ledgers/`.
- `tools.history.verify_routing` checks route tree integrity, parent links, route lifecycle fields, ledger paths, and referenced history entries.
- Deleting a classification means removing it from active use through `status=retired` or `status=moved`; the audit trail must remain.

## Documentation Separation Policy

- `docs/README.md` is the single canonical SEAM Wiki home. It is a navigation
  layer over existing authorities, not a second place to maintain volatile
  product claims, status, benchmark results, or plans.
- Every active `docs/**/*.md` page must remain reachable from the wiki home.
  `python -m tools.docs.verify_wiki` uses CommonMark parsing to enforce coverage
  and safe rendered local links across every reachable page. It also enforces
  the report-registry contract below. The commit hook exports and checks the
  exact Git index so an unstaged repair cannot mask invalid staged navigation;
  the working-tree verifier also runs in closeout, agent preflight, and required
  CI.
- `docs/audits/` is the canonical tracked home for dated, human-readable SEAM
  reports, including visual status reports, focused investigations,
  architecture assessments, and interpreted benchmark reports. Every new
  report is date-slug named, registered in `docs/audits/INDEX.md`, and linked to
  its latest governing HISTORY entry. From the registry's prospective
  `policy_start`, every new report also declares an evidence manifest: either
  no raw artifacts or each durable artifact's path and SHA-256. Raw benchmark
  bundles remain in their configured durable artifact store or ignored run
  directory; historical reports before that boundary are not rewritten.
- Inactive docs, old handoffs, superseded setup notes, and historical coding artifacts live under `docs/archive/`.
- Archived docs are traceability records, not current instructions.
- When old prose is useful, rewrite the current part into an active doc and point to `HISTORY#NNN`; do not duplicate stale context across active docs.

## Code Separation Policy

- Active runtime code lives in `seam_runtime/` and `seam.py`.
- Active operator/dev tooling lives in `tools/`, `scripts/`, and `installers/`.
- There is no `experimental/` tree. It was removed in HISTORY#285; nothing in
  this repo is experimental. See `docs/CODE_LAYOUT.md`.
- Inactive or retired code lives under `archive/code/` and must not be imported, packaged, or used as current behavior.
- Generated build copies live in ignored paths (`build/` or `archive/code/generated-build*/`) and should not guide implementation decisions.
- The current code map is `docs/CODE_LAYOUT.md`.

## Lint Policy

- `ruff` is the one general-purpose Python linter (install via `seam-suite[lint]`); config lives in `pyproject.toml`'s `[tool.ruff]`/`[tool.ruff.lint]`. Rule set is deliberately narrow (`E4`, `E7`, `E9`, `F`, `I`) — no `E501`/pure-style rules, no mypy/type-check gate yet.
- The dev-only `seam-suite[lint]` extra also carries `markdown-it-py`, which gives the
  required wiki verifier actual CommonMark semantics without adding a runtime
  dependency to SEAM.
- `extend-exclude` skips `archive/` and `build/` (retired/generated code, never a gate). `per-file-ignores` carries structural `E402` exemptions for `seam_runtime/dashboard.py` (optional rich/textual import guards) and `installers/install_seam.py` (sys.path-before-import) — both intentional, not accidents.
- **`ruff check --fix`'s F401 (unused-import) removal is not always safe**: it only sees usage within the same file, so it can silently delete (a) public re-export facades like `seam.py`'s `from seam_runtime.runtime import SeamRuntime` (kept alive only for downstream `from seam import X`, nothing inside the file calls it), and (b) test-monkeypatch attribute targets — `tools/history/test_history_tools.py`'s `_MultiPatch` patches module attributes by string name via `getattr`/`setattr`, not `from module import name`, so a plain grep won't find the usage either. Before trusting any F401 removal (auto or manual), grep for `from <module> import.*NAME` / `<module>.NAME` AND for `getattr(`/`setattr(`/`monkeypatch.setattr(` references to that name across `tests/`, `test_seam_all/`, `tools/`. If either finds a hit, keep the import with `# noqa: F401` and a one-line comment stating which case it is.

## Runtime Service Safety Policy

- External services for real-adapter tests (for example Docker pgvector) must be started only for the active test window.
- Container lifecycle (operator, 2026-11-26; supersedes "stopped and removed"; see HISTORY#707):
  - **Vital service containers** are named, reused by a recurring Seam workflow (test suite,
    CI, a running surface) or hold data that is needed. They are started when a run needs
    them, stopped when it ends, and kept. Current list: `seam-pgvector` (compose service
    `pgvector`, named volume `pgvector-data`). One is deleted only when creating it fresh
    each time is the better practice, with its data kept in a named volume.
  - **Temporary containers** (one task, one test, one command) are removed when that task
    ends: `docker run --rm`, or `docker rm -v` after stopping. One-off images built for them
    are removed too.
  - A repeated task whose container is not on the vital list: ask the operator once whether
    to keep it, and record the answer in the list above.
  - **Evidence before removal.** Before any container is removed, every output that is
    evidence for a decision (data proving a bug, the reason for a fix or policy change, a
    benchmark result) is copied out, hashed with SHA-256, and cited in the HISTORY entry
    for that decision. `.seam/evidence/` is ignored and local to one machine, so evidence
    that a later change must not contradict is made durable in tracked form: the smallest
    reproducing case as a regression test or fixture (preferred; a reintroduced bug then
    fails CI), a `docs/audits/` report with an evidence manifest, or a configured external
    evidence archive. Before changing a rule or component that an earlier fix touched,
    read that fix's recorded evidence so the fixed error is not recreated.
  - Remove only containers the session created. Named volumes and other owners' data
    need operator confirmation.
- Prefer non-conflicting ports for temporary services and verify they are released after cleanup.
- Keep resource monitoring lightweight during runs (snapshot checks or low-frequency polling) to avoid adding load.
- If a run fails or exits early, perform the same shutdown/cleanup sequence before continuing.
- Default guardrail for local runs: warn around `82%` RAM usage and treat `90%` RAM as hard limit unless explicitly overridden for a task.
- Use `scripts/run_guarded.ps1` for heavy commands so CPU/RAM/disk are watched during execution.
- Use `scripts/run_real_adapters_guarded.ps1` for end-to-end real-adapter validation; it starts pgvector, runs guarded checks, and cleans up containers/artifacts on exit.
- Archive benchmarks with `scripts/store_benchmark.ps1` to keep publication-required hashes and reproducibility metadata in Documents; outputs are sequence+time indexed and blocked from writing inside the git repo by default.

## REST API Policy

- REST/browser server dependencies are included in the default Suite; `server`
  remains a compatible extra alias. Starting the server is an operator choice.
- `seam serve` and `seam-server` run the FastAPI/Uvicorn surface against the configured SQLite database.
- Protected endpoints require `Authorization: Bearer <token>` when `SEAM_API_TOKEN` is set; leave that variable unset only for trusted local development.
- Bearer-token-only operation authenticates one trusted deployment boundary;
  it does not identify principals and must not be described as shared hosted
  tenancy.
- Published Track S S6 optionally resolves a bearer credential
  to a stable in-process principal. The environment adapter binds
  `SEAM_API_TOKEN` to `SEAM_API_PRINCIPAL`; injected deployments may supply a
  resolver directly. Principal mode requires a stable injected public-ID key or
  `SEAM_API_PUBLIC_ID_KEY` of at least 32 bytes, derives internal tenant and
  namespace identity from the subject, and disables legacy private data routes.
- Candidate principal mode cannot silently run unbounded: unset or zero rate-
  limit configuration resolves to 60 requests per minute. Invalid/rotating
  credentials share a bounded client-address pre-resolver bucket, successful
  requests release that reservation and use a stable subject bucket, and
  multi-worker launch is refused unless an upstream shared limiter is
  explicitly acknowledged. Legacy token-only mode preserves its configured
  zero/unset behavior.
- An injected principal resolver must declare the exact `process_workers`
  topology when creating the app. The same process-local limiter refusal then
  applies to injected and environment adapters; omission is a startup error,
  not an assumed single-worker deployment.
- SQLite runtime canonical writes, vector projection/compensation, scoped
  delete planning/apply, and public-handle publication share a reentrant
  cross-process file lock keyed to the resolved store path. The lock is stored
  beside the database under the store directory's permissions and uses a
  bounded 60-second nonblocking acquisition loop on POSIX and Windows. This is
  canonical/projection atomicity across local workers; it is not an upstream
  shared request limiter or distributed-database claim.
- Principal authentication uses three bounded process-local budgets: a
  client/IP reservation for pre-parse work and rotating invalid credentials, a
  non-released credential-fingerprint budget for resolver invocations, and a
  stable hashed principal budget for authenticated requests. The credential
  budget refuses new fingerprints at key-map capacity rather than evicting a
  live reservation. Successful authentication releases only the client/IP
  reservation, so separate principals sharing one address remain independent
  without allowing one valid credential to invoke an injected resolver beyond
  its request budget.
- Protected principal-mode data routes are `POST /v1/memories`,
  `POST /v1/memories/recall`, `POST /v1/context`, and
  `POST /v1/memories/correct` plus `POST /v1/memories/delete`. Correction and
  delete accept only exact indexed, generation-
  bound opaque handles inside the caller's derived tenant/namespace/scope and
  reuses the existing G6 lifecycle plan/apply and recoverable-cleanup contracts.
  Recall/context registration verifies the canonical generation in the same
  write transaction and shares the runtime projection lock with write
  compensation; cross-process rollback additionally preserves concurrent
  handle rows only when they still match the restored active canonical
  generation. Deleted records cannot publish or resolve handles. Same-key
  delete retries resume the existing operation only while no target has a new
  live generation, with every public apply fast path rechecking that condition
  inside the lifecycle transaction, including a planner that raced and returned
  an existing operation. Deletion plans recheck generation inside the
  canonical delete transaction; writes overlapping an active tenant-indexed
  scoped deletion refuse. Principal mode blocks disallowed route/method pairs
  before router matching, normalizes the ASGI `root_path`, and allows CORS
  preflights for its five data routes. Deliberate-memory admission, dimensions,
  views, lifecycle status, and correction reached protected main through PR
  #233 at merge `0b07244`; that is source publication, not deployment proof.
- `/health` is unauthenticated for local service checks but still participates in the same rate limiter.
- Rate limiting is configured by `SEAM_API_RATE_LIMIT_PER_MINUTE` or
  `SEAM_API_RATE_LIMIT`; `0` or unset disables the limiter in legacy mode and
  selects the bounded 60-request/minute default in candidate principal mode.
- Legacy/custom local development origins `http://127.0.0.1:5173` and
  `http://localhost:5173` remain allowed by default through CORS. The active
  bundled WebUI is same-origin; the old Vite source is archived. Override with
  `SEAM_API_CORS_ORIGINS`, or set it to `0`, `false`, `off`, or `none`
  to disable CORS.
- API handlers must use existing `SeamRuntime` behavior and public report `to_dict()` methods rather than inventing parallel response fields.
- POST/PUT/PATCH bodies are bounded by `SEAM_API_MAX_BODY_BYTES` (default `5000000`; `0` disables). Oversized requests return HTTP 413 before endpoint handlers run.
- Private REST `POST /persist` is create-only at the HTTP boundary. It checks
  canonical id collisions while holding the SQLite write lock and returns a
  content-free HTTP 409 without changing the existing row. Direct
  `SeamRuntime` and store persistence remain deliberate internal upsert paths.
- Authenticated REST servers refuse non-loopback binds such as `0.0.0.0` unless the operator intentionally sets `SEAM_API_ALLOW_INSECURE_REMOTE=1` or places the API behind a TLS terminator. Bearer-token deployments should prefer loopback plus TLS reverse proxy for remote access.
- The built-in rate limiter is process-local. If `SEAM_API_RATE_LIMIT_PER_MINUTE` is enabled, `seam serve --workers` greater than 1 is refused unless `SEAM_API_ALLOW_PROCESS_LOCAL_RATE_LIMIT=1` is set after an external shared limiter is in front. `SEAM_API_RATE_LIMIT_MAX_KEYS` bounds tracked client keys.
- The `/chat` endpoint's outbound provider call is SSRF-guarded by a host allowlist: the caller-supplied `base_url` host must be a built-in provider (`_BUILTIN_CHAT_HOSTS`) or loopback (local Ollama); arbitrary hosts are rejected. Operators permit additional custom/self-hosted providers via `SEAM_CHAT_ALLOWED_HOSTS` (comma-separated) — an operator-set knob, never caller-set. The allowlist closes DNS-rebinding by construction; a resolved-IP range check (private/link-local/reserved/multicast/unspecified rejected, loopback exempt) is kept as defense-in-depth, and the outbound opener refuses 3xx redirects so a validated host cannot bounce to an internal address.
- Buffered `/chat` provider responses are bounded by
  `SEAM_CHAT_MAX_RESPONSE_BYTES` (default `5000000`). Declared oversized
  bodies refuse before reading; undeclared or malformed-length bodies are read
  through the same hard allocation cap. A rejected response is never compiled
  or persisted.
- Process-environment chat credentials are bound one-to-one to their built-in
  provider hosts. A request cannot select another variable name, custom hosts
  require an explicit caller-owned key, and validated loopback targets never
  consult `os.environ`. Both `/chat` and `/chat/stream` use the same resolver.
  `SEAM_API_TOKEN` remains optional only for explicitly trusted local
  development; automatic first-launch token provisioning is a separate
  authentication/UX policy boundary and is not implied by the credential-
  forwarding fix.
- Operator surfaces must distinguish live, unavailable, and demo data. Browser-
  local timers, random metrics, mock records, or fake command results must never
  be presented as successful runtime actions, and provider credentials must not
  be persisted in browser `localStorage`. Truthful backend acknowledgement and
  explicit error states precede beta or production-readiness claims.

## Benchmark Publication Policy

Holographic Surface claims must report `surface_exact_rate`, payload hash match
rate, direct query exactness, stored surface lookup, stored surface query after
original-output deletion, repair success, repair query exactness, and the PNG
mode (`bw1`, `rgb`/`rgb24`, explicit `rgba32`, or explicit `rgba64`).

Graph or reasoning-pattern superiority claims must also satisfy the R3 matched-
causal portfolio and independent R4 reproduction gate in
`docs/audits/2026-08-18-graph-benchmark-readiness-research.md`. LoCoMo-only,
implementation-conformance, saturated-parity, and provider-free placeholder
results must stay scoped to those narrower claims.

Published benchmark statements must include:

- command used
- bundle hash
- per-case hashes
- fixture hashes
- tokenizer/dependency state
- git SHA
- benchmark diff output comparing the claim run against its baseline
- benchmark gate output from `seam benchmark gate <bundle> [--baseline <run-a>]`
- holdout result bundle when the statement is an external or publication claim

Holdout benchmark fixtures live under `benchmarks/fixtures/holdout/` and are ignored by git by default. They must be run only with `seam benchmark run --holdout --confirm-holdout`, and default holdout result bundles are written separately under `benchmarks/runs/holdout/`.

## Benchmark Dataset Integrity Policy

The LoCoMo dataset was once lost because it lived only on the near-full root volume (`/`). To prevent silent recurrence, benchmark source datasets follow defense-in-depth:

- The canonical LoCoMo dataset is committed in-repo at `benchmarks/external/locomo/data/locomo10.json` (so it lives on T7 and offsite via the private GitHub repo), never only on the root volume.
- `benchmarks/external/locomo/data/locomo10.manifest.json` pins the source URL, SHA256, byte size, and sample/QA/category counts. Treat the SHA256 as the integrity authority — LoCoMo releases reuse `sample_id` labels across different content, so verify by hash, not by label.
- `python -m tools.benchmarks.restore_locomo` restores and SHA-verifies the dataset from, in priority order: the in-repo copy → the T7 durable copy (`.dataset_store/locomo/`) → the canonical network source. Use `--verify` before any run, `--ensure` to repair all standard locations, `--to <path>` for a specific target.
- The no-paid LoCoMo path (`--answerer none --judge none`) runs self-contained on the local `SQLiteVectorAdapter` with local `BAAI/bge-small-en-v1.5` embeddings; it does NOT require the Docker pgvector service. SQLite-vector and pgvector are score-equivalent for this workload (verified: both reproduce `context_recall_mean=0.528308`).
- `--keep-db` reuses per-scope SQLite DBs by `sample_id`; never reuse DBs ingested from a different dataset release on the same `--db-path`, or retrieval silently reads the wrong conversation. Use a fresh `--db-path` when the dataset version changes.
