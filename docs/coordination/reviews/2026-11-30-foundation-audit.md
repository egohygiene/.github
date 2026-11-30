# Organization backlog and foundation audit — November 30, 2026

**The foundation is substantially implemented, but completion is spread across source, qualification, release, adoption and human decisions.** Reconcile those stages and freeze a finite first acceptance package. Rebuilding already-delivered capabilities or requiring every optional roadmap to close will make the system harder to finish.

This is a public, advisory audit and architecture/execution proposal. It changes no issue state, provider setting, policy, source implementation, release or deployment. Existing owners and accepted decisions remain authoritative.

## Read this packet

- [Architecture, contract composition and finite finish line](2026-11-30-foundation-architecture.md)
- [Three real consumers: architecture diagram, acceptance matrix and finite gates](2026-11-30-three-consumer-architecture.md)
- [Proposed first ten scopes, source work and parallel delivery lanes](2026-11-30-foundation-execution-plan.md)
- [Every open public issue: CSV](foundation-audit-2026-11-30/issues.csv) / [machine-readable inventory](foundation-audit-2026-11-30/public-inventory.json)
- [Open PR queue](foundation-audit-2026-11-30/pull-requests.csv), [repository/head census](foundation-audit-2026-11-30/repositories.csv), [selected typed dependency conditions](foundation-audit-2026-11-30/dependencies.json)
- Detailed reviews: [Identity](foundation-audit-2026-11-30/identity.md), [Realm/Mantle](foundation-audit-2026-11-30/runtime.md), [Hygiene/contracts](foundation-audit-2026-11-30/contracts.md), [Empathy/Holon/EgoLint](foundation-audit-2026-11-30/consumers.md), [Aether/Relay](foundation-audit-2026-11-30/automation.md), [Pace/Observatory/products](foundation-audit-2026-11-30/fleet-apps.md)

## Inventory and coverage

Captured **November30,00:54:47–00:55:03 EST** (`05:54:47–05:55:03Z`) through fully paginated organization repository, per-repository open-issue/open-PR, default-ref and release reads.

| Public scope at capture                                         | Count |
| --------------------------------------------------------------- | ----: |
| Repositories                                                    |    30 |
| Open issues, excluding PRs                                      |   582 |
| Open PRs                                                        |    40 |
| Draft PRs                                                       |    16 |
| Dependency-titled PRs                                           |    18 |
| Issues receiving detailed foundation/fleet owner review         |   286 |
| Other individual issues inventoried and routed for owner review |   296 |

Counts describe the captured public snapshot, before this audit PR. Nonpublic inventories and content are outside this public packet. Individual source correctness, current runtime/native/hosted qualification and full original acceptance were not established for all582 issues. Other product repositories received bounded source/PR-queue review with limits recorded individually.

The [previous137-entry five-repository cohort comparison](foundation-audit-2026-11-30/cohort-comparison.json) retains125 open original issues and12 directly reverified closed issues, matching its latest November15 dispositions. Six new open issues were added in those same five repositories. This is a cohort comparison, not an older organization-total comparison: source work and qualification can advance without issue closure.

This is a source/backlog/contract audit. No tests, builds, workflow dispatches or native-machine qualification were run. Referenced historical receipts retain their original source, scope and clock; selected release assets and retained evidence were inspected without relabeling them current-head execution. Time-qualified older handoffs are historical context, not automatically false merely because their candidate later merged.

| Repository    | Open issues | Open PRs | Immediate interpretation                                                                                        |
| ------------- | ----------: | -------: | --------------------------------------------------------------------------------------------------------------- |
| egohygiene.io |          62 |        2 | Site/store surfaces and two product-gallery drafts; select a finite product/site acceptance cut.                |
| Relay         |          58 |        0 | Many collectors/renderers are implemented; qualification, owner inputs and release/adoption remain distinct.    |
| Realm         |          41 |        1 | Core image/profile source plus a large optional workstation/tool/service backlog.                               |
| .github       |          34 |        0 | Coordination, module acceptance and owner/account decisions; do not centralize specialist implementations.      |
| Mindgarden    |          33 |        1 | Knowledge/workspace product backlog; private diagnostics draft is a separate consumer scope.                    |
| Hygiene       |          32 |        0 | Contract/policy source and explicit proposed/human lifecycle gates.                                             |
| Antidote      |          30 |        0 | Broader capability/research work, not a prerequisite for the selected first foundation.                         |
| EgoLint       |          29 |        0 | Existing correctness work needs acceptance reconciliation;92/94 are concrete remaining code slices.             |
| Holon         |          28 |        0 | Guarded materialization exists; optional evaluations, contract inputs and broader release acceptance remain.    |
| Aether        |          27 |        0 | Portable compiler/contracts exist; source, stable distribution and live consumer proof differ.                  |
| Flow          |          27 |        0 | Workflow product scope has its own native/qualification boundaries.                                             |
| Pace          |          25 |        2 | Existing convergence/observation source; two observation-only drafts do not prove fleet adoption.               |
| Observatory   |          19 |        2 | Core and domain read models exist; metadata-only drafts and actual source/consumer/fleet proof remain separate. |
| Aniflow       |          18 |        3 | Preserve ordered264→265→266 implementation stack and actual media qualification.                                |
| Store         |          16 |        2 | Separate reusable code from the current egohygiene.io-owned V1 product journey.                                 |
| Akashic       |          15 |        5 | Resource additions, dependency updates and private-review prototype need separate review.                       |
| Deckystream   |          13 |        2 | Existing finite product finishing campaign plus dependency PRs; not all foundation work is a prerequisite.      |
| Mantle        |          11 |        0 | Strong current source proof, no published artifact; Mac adoption and optional work are separate.                |
| Sanctuary     |          11 |        1 | Incubation/intake; preserve provenance and owner decisions.                                                     |
| Empathy       |          10 |        1 | Golden consumer/source graduation remains; accepted website/knowledge/mailmap work is already closed.           |
| Optiflow      |           9 |        9 | Dependency review queue; real replacement/qualification safety gate remains.                                    |
| Mindcap       |           8 |        1 | Capture/review product work, with a selected Chrome-bookmark draft.                                             |
| Identity      |           6 |        0 | Recent merged finishing work, stale remaining checklists and genuine final self-source/release acceptance.      |
| Renderflow    |           6 |        0 | Bounded media producer/runtime qualification, independent of blanket fleet completion.                          |
| Reflector     |           5 |        3 | Integration/publication draft and dependency updates; exact reviewed consumer interfaces matter.                |
| Beacon        |           3 |        0 | Documentation/product work stays with its owner.                                                                |
| Athena        |           2 |        0 | Research/provenance/licensing choices are explicit owner work.                                                  |
| Civics        |           2 |        3 | Overlapping data-refresh PRs have a concrete repeated-branch maintenance cause.                                 |
| Filament      |           2 |        0 | Existing pilot is accepted; infrastructure-engine selection is not implicitly decided.                          |
| Ethics        |           0 |        2 | Deployed-state documentation and a separate evolving essay; zero issues does not make every PR ready.           |

The issue register reuses the existing advisory `foundation-execution.v1.json` disposition vocabulary. `ready-source` means only a proposed bounded source checkpoint, not full issue closure, publication or required enforcement. `needs-live-proof` includes acceptance/receipt reconciliation; it does not automatically require rerunning unchanged checks. Unreviewed individual product readiness is explicitly `tracking`/owner-scope review. The dependency notes are selected source-backed conditions, not an exhaustive executable dependency closure for every issue.

## What has actually come together

1. **The ownership architecture already exists.** Hygiene governs policy/applicability/catalogs; Aether and Identity own specialist contracts/compilers; Empathy composes/proves; Holon materializes; EgoLint validates; Relay executes; Pace converges; Observatory observes. Most integration problems have existing owner issues.
2. **Whole-repository composition already exists.** Empathy3.0.0/schema1.2.0 is more than a folder of templates. The missing work is authoritative semantic references, compatibility, lifecycle and consumer proof. Hygiene42 owns the portable profile/lock gap; no new universal platform is justified.
3. **Substantial implementation is hidden behind open issues.** Identity167–169 merged on November30. EgoLint87/88/89 already have merged correctness fixes and eight unchanged source/test/fixture blobs. Relay146–153 already contain major collector/composition/intake/retention/search/fleet source slices. Observatory already implements core, Health, Audits, Sanity, Search attribution and public admission.
4. **Several prior follow-ups are finished.** Holon109 and its earlier focused fixes are closed; Empathy64/65/100/140 are closed. Repeating those implementations would be regression/drift risk.
5. **Source progress has not consistently become distribution/adoption.** Identity stable assets were verified, but current main is273 commits newer while still declaring1.0.0. Mantle current source has real Linux/macOS proof but lacks its required exact-main manual qualification and any published release. Realm has no established current published image acceptance from this audit.

## What is slowing completion

| Problem                                                  | Concrete consequence                                                                                      | Next correction                                                                                         |
| -------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| Open issue means several different stages                | Implemented work gets redesigned while its original proof/checklist remains open.                         | Track code, proof, release, adoption and human decisions separately; reconcile first.                   |
| “Whole repo contract” is confused with another framework | More competing schemas/resolvers/registries and ownership ambiguity.                                      | Extend existing composition with producer-owned semantic references and a compatible lock.              |
| All optional work is treated as foundation               | Realm services/platforms, private Mac adoption and cross-organization programs make the finish line move. | Freeze one supported core/profile; retain optional milestones separately.                               |
| Presence or exit code is mistaken for semantics          | A file exists while native validity/output coverage remains unknown.                                      | Delegate native structured validation; keep unsupported/runtime/drift states distinct.                  |
| Pin and package identities drift                         | The same version name can refer to substantially different code/capabilities.                             | Bind exact source/schema/profile/runtime/artifact compatibility and rollback.                           |
| Scheduling is confused with technical dependency         | Attributes or ordinary engine work appears blocked by all Identity/fleet work.                            | Keep explicit work-order gates while separating build, runtime, release, acceptance and optional edges. |

Current uncertainty is concentrated in these boundaries, not evidence that every repo should be rewritten. Source-only and qualification-deferred scopes must stay labeled honestly until actual acceptance.

## Refactors worth doing

| Priority | Evidence-backed target                 | Scope and safeguard                                                                                                                                                                   |
| -------- | -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1        | Acceptance/navigation reconciliation   | Identity80/82/88, EgoLint87/88/89, journal and read-model scopes. Preserve original criteria; no automatic closure.                                                                   |
| 2        | Semantic contract delegation           | Identity machine source/output boundary; existing composition currently has some structural-only artifacts. No copied validation or English-stderr parsing.                           |
| 3        | Empathy incubation graduation          | 79's provenance/destination/consumer ledger before each separately reviewed cleanup; no broad deletion.                                                                               |
| 4        | Repeated producer-pin review           | Generate a read-only update/verification plan while retaining independent lock semantics and exact historical rollback.                                                               |
| 5        | Aether projection owned-output closure | Other builders detect unexpected managed output; projection checking lacks that guard. No current unexpected-file drift was observed.                                                 |
| 6        | Civics recurring refresh PRs           | Current workflow creates a run-named branch/new PR each time; three PRs touch the same five paths from an older base. Review/supersede deliberately, then use one guarded refresh PR. |

The audit does not justify a language/framework migration, another registry, blanket generated-file cleanup, global pin bumps or a universal tooling image.

## Recommended way forward

Start with the [ten reconciliation scopes](2026-11-30-foundation-execution-plan.md#wave-1-reconcile-ten-implemented-scopes-before-adding-replacement-code), while EgoLint92/94 and finite contract/reference design can run in parallel. Finish Identity as an early reusable producer, with actual self-source, quality, release and consumer acceptance. Keep the independent Mantle26→Realm67 artifact path concrete.

Settle the [five architecture/work-order decisions](2026-11-30-foundation-architecture.md#decisions-to-settle-once) in one review, especially finite scope, existing contract ownership, provider applicability, the gitignore/attributes boundary and parked broad release work. Preserve current mandatory files and proposed policy states until reviewed changes actually occur.

**Use three real consumers to force portability:** Ego Hygiene and Incompris LLC as Organizations, plus `szmyty` as a personal User account. The [three-consumer design](2026-11-30-three-consumer-architecture.md) separates shared contracts/tools from each instance's identity, policy, catalog, lock and isolated state. The public synthetic fixture is a separate test case. Actual read-only Incompris/personal inventories and source-based candidate assessments are retained privately; this dated public census is unchanged and contains no private inventory or adoption proof. The minimum core checkpoint is one selected canary per real namespace; Hygiene43's full Incompris three-shape program and separate greenfield acceptance remain distinct.

Use existing .github23/32, Hygiene42/43/76, Identity116, Mantle45/26, Realm60 and Pace25. This packet opens no duplicate issue program and does not close any parent. It is a concrete starting point for the next source/evidence batches and for promoting the selected architecture through its existing owners.
