# Foundation architecture and a finite finish line — proposal

Status: proposed coordination sketch, not a new normative contract, accepted ADR, release, or rollout authorization. This applies the existing Hygiene strategy and owner contracts to a finite first foundation. The [audit](2026-11-30-foundation-audit.md) records observed implementation; the [execution plan](2026-11-30-foundation-execution-plan.md) proposes the next work.

## Start from the system that exists

The organization already has most of the right responsibilities. The missing integration is a compatible, inspectable selection of them. A new shared-contract repository, universal generator, or replacement validator would add another authority to reconcile.

- [Hygiene's existing organization strategy](https://github.com/egohygiene/hygiene/blob/e296539a8891ba75ebe3f9816fb7aec5c7c1fc21/organization/roadmap.v1.json) retains ORG-I001 foundations/evidence, I002 delivery, I003 the control plane, I004 reusable organizations and I005 optional research. Its initial placement/dependencies are proposed, not an execution lock. Keep those identifiers.
- [Empathy's foundation catalog](https://github.com/egohygiene/empathy/blob/3da38a4a6b715ee240edad9c27363f1085cea108/foundation/catalog.json) already provides whole-repository artifact/profile composition, version3.0.0/schema1.2.0. Holon and EgoLint have existing materialization/validation envelopes. Extend their references and semantic delegation where demonstrated gaps exist.
- [Hygiene42](https://github.com/egohygiene/hygiene/issues/42) already owns the missing organization-neutral consumer profile and compatibility/distribution lock. A first schema/reference checkpoint can be prepared now. Its complete private second-organization and portability acceptance belongs to I004; it must not become a prerequisite for every first-organization file contract.
- Hygiene remains the repository-catalog/architecture owner. [.github42](https://github.com/egohygiene/.github/issues/42) already records the conflict in its original registry-location proposal. Organization discovery or a dashboard directory does not create another canonical registry.

## Responsibility map

| Responsibility                                                                                | Canonical owner | Boundary                                                                                                      |
| --------------------------------------------------------------------------------------------- | --------------- | ------------------------------------------------------------------------------------------------------------- |
| Required capabilities, applicability, policy, lifecycle and organization architecture/catalog | Hygiene         | Select obligations and accepted/proposed states; reference specialist semantics.                              |
| Portable specifications, schemas, instructions, skills and projections                        | Aether          | Publish reusable contract artifacts through the existing compiler/distribution boundary.                      |
| Identity source, semantic validation, approved assets and selected output generation          | Identity        | Own brand semantics and its machine interfaces; software checks cannot grant creative approval.               |
| Golden repository baseline, artifact/profile composition and integration scenarios            | Empathy         | Compose and prove canonical producers; graduate historical incubations rather than duplicate implementations. |
| Planning, materialization, managed ownership and recovery                                     | Holon           | Apply selected intent through guarded plans; do not decide policy or creative facts.                          |
| Validation planning, delegated checks and normalized diagnostics                              | EgoLint         | Validate through owner interfaces; distinguish source validity, execution failure and unknown coverage.       |
| CI, GitHub adapters, retained evidence and publication execution                              | Relay           | Orchestrate reviewed immutable tools; do not redefine their semantics.                                        |
| Portable shell/workstation behavior                                                           | Mantle          | Remain independently useful without Realm.                                                                    |
| Development images, tool acquisition, workspace/runtime profiles                              | Realm           | Package selected capabilities; optional development tooling is not a universal application runtime.           |
| Desired-state planning and reviewed fleet convergence                                         | Pace            | Propose bounded adoption waves and preserve exceptions/rollback.                                              |
| Observation, attributed read models and public admission                                      | Observatory     | Report evidence without promoting it to intent, approval or adoption.                                         |
| Organization coordination and dashboard publication                                           | .github         | Link owners, work and evidence; retain the website owner as the UI compositor.                                |

```mermaid
flowchart TD
  H[Hygiene: policy and applicability]
  A[Aether: portable contracts]
  I[Identity: identity contracts and tools]
  C[Empathy: selected catalog and repository intent]
  L[Compatible producer references and resolved lock]
  M[Holon: plan and materialize]
  V[EgoLint: validate and delegate]
  G[Empathy and selected consumer: prove integration]
  X[Relay: execute and retain evidence]
  P[Pace: reviewed adoption]
  O[Observatory: observe]
  D[Repository and organization dashboards]
  S[Mantle: independent shell artifact]
  R[Realm: selected development runtime]
  H --> C
  A --> C
  I -. selected identity capability .-> C
  C --> L
  L --> M
  L --> V
  M --> G
  V --> G
  G --> X
  X --> P
  X --> O
  P --> O
  O --> D
  S --> R
  R -. selected environment .-> G
```

The diagram shows responsibility/data flow, not a claim that every node must finish before any downstream source work starts. Build/runtime prerequisites, optional integrations, acceptance evidence, scheduling and proposed strategy are different edges. The [dependency map](foundation-audit-2026-11-30/dependencies.json) records selected conditions explicitly.

## A file contract and a repository contract

A file contract needs a purpose/path, semantic owner, versioned input/validation interface, applicability, safe local variation, output ownership, update/migration rules, compatibility and actual acceptance evidence. Required-file presence is only one check.

The repository contract selects a compatible set of those contracts and capabilities. Use the existing catalog/manifest closure, with references to producer-owned semantics. Hygiene42 supplies the organization/profile/distribution boundary; it does not move all implementations into Hygiene.

| Reference field                                                                  | Required distinction                                                                     |
| -------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Stable capability/contract ID and semantic owner                                 | Separate identity from a GitHub repository's current location.                           |
| Schema, catalog/profile and implementation versions                              | Same version text does not mean the same implementation.                                 |
| Exact producer revision, literal source path and digest                          | No mutable default-branch dependency in a frozen selection.                              |
| Released package/binary/image/workflow identity, when used                       | A source pin, tag, unsigned candidate and authenticated release are different artifacts. |
| Runtime/tool lock and versioned machine validation interface                     | Prepare tools explicitly; checking does not install, generate or repair implicitly.      |
| Applicability, required/optional state, conflicts and supported extension points | Repository variations cannot silently replace organization requirements.                 |
| Managed path/region ownership and update behavior                                | Reject overlapping writers; do not apply one merge algorithm to every file family.       |
| Consumer revision, provenance, privacy and freshness                             | Attribute each result to the actual source and execution.                                |
| Migration/deprecation and exact prior rollback target                            | Preserve authored content and recoverable history.                                       |

These are proposed reference requirements, not a newly invented manifest schema or filename. The first implementation belongs in the existing Hygiene42 and Empathy composition seams. Hygiene's [documentation profile](https://github.com/egohygiene/hygiene/blob/e296539a8891ba75ebe3f9816fb7aec5c7c1fc21/catalog/repository-documentation-profile.json) already demonstrates exact-hash composition of native applicability resolvers.

### Preserve family-specific semantics

| Family                                            | First contract question                                                                                                                          | Existing work                                                                                                                                                                                  |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `.identity/**` and generated brand outputs        | Which repositories/surfaces require a declaration, selected outputs, or a complete public kit? Delegate source and output semantics to Identity. | Identity116/98, Hygiene128; current product-profile presence is not v1 semantic conformance.                                                                                                   |
| `.gitignore`                                      | Which baseline/profile/local rules apply, and how are precedence and local intent preserved?                                                     | Existing accepted Empathy1.1 inputs and the Holon/EgoLint/Relay/Pace handoff in .github32. Keep compatibility with the later whole-repo catalog explicit.                                      |
| `.gitattributes`                                  | Per-attribute/nested precedence, normalization, binary round trips and review visibility.                                                        | Empathy91. Gitignore ordering is not an attributes merge algorithm.                                                                                                                            |
| `LICENSE`, conditional notices and source headers | Who chose the license, what rights/notices apply, and which checks can verify those facts?                                                       | Empathy currently checks structural presence; reuse REUSE semantics and the file ledger. Copywrite evaluation and individual product licensing proposals are not a universal license contract. |
| `.mailmap`                                        | Preserve known aliases and local extension without inventing identities.                                                                         | Empathy100 is already closed; do not restart it.                                                                                                                                               |
| `AGENTS.md`, `CONTINUITY.md`, generated context   | Authored instructions, operational evidence and generated context have separate owners and updates.                                              | Existing Aether contracts, Hygiene applicability, Holon/EgoLint/Relay/Pace integrations.                                                                                                       |
| Release, environment, site and language files     | Apply only to the selected product/runtime/publishing capability.                                                                                | Existing owner profiles and issues; no universal Docker, act, GPU, cloud, language stack or full Brand Kit.                                                                                    |

The [17-family contract review](foundation-audit-2026-11-30/contracts.md) supplies the fuller matrix.

## Identity first, without a bootstrap cycle

Finish Identity early because many consumers need its source and output contracts. That does not make it a prerequisite for defining `.gitattributes`, licensing, CI wrappers or ordinary Aether/Relay engines. Current Identity core is independently usable; selected web/framework integrations are conditional.

Identity has two published releases, but current main is273 commits beyond stable while still declaring1.0.0. Stable assets were independently checksum-checked; their existence does not qualify every newer v1 capability. Freeze exact compatibility, finish the current engineering/quality and actual self-source work, publish the selected compatible artifact, then prove one contrasting consumer before closing116.

Hygiene128 explicitly preserves the order Identity116 → shared requirement → materialize/validate/adopt. Inventory and interface design can proceed independently; this audit does not silently start the held rollout. Current source diagnostics already use a machine report. Selected-output verification still needs an agreed structured boundary; generic exit1 and English stderr cannot safely classify all invalid/runtime/drift cases.

## Runtime is a parallel delivery lane

Mantle does not require Realm. Its current source has real Linux/macOS qualification, but no published artifact; the required exact-main manual qualification remains missing. Finish the existing Mantle26 producer/release acceptance, then Realm67 can consume a verified artifact and a real selected interpreter. `bin/mantle` is a management CLI, not a login shell; rich interactive selection and Dockerfile build-shell settings are separate.

Realm already contains substantial image/profile/workspace implementation. Its finite core still needs honest native image/scanner/distribution proof. Optional full images, Nix, AI services, confidential workspaces, dashboards and additional platforms are separate profiles. The maintainer's actual Mac inventory and reversible cutover remain a selected private adoption journey, not a universal bootstrap prerequisite.

## Second-organization pilot: Incompris LLC

Use **Incompris LLC as the real second consumer** of the structure, alongside Ego Hygiene's own dogfood. This follows the existing [Hygiene42 contract](https://github.com/egohygiene/hygiene/issues/42) and [Hygiene43 reusable-platform program](https://github.com/egohygiene/hygiene/issues/43); it creates no parallel platform or registry.

| Consumer                        | Purpose                                                                                       | Evidence boundary                                                                                                                                          |
| ------------------------------- | --------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Ego Hygiene                     | First organization consuming its selected shared platform artifacts.                          | Its own identity, policies, catalog, locks and attributed acceptance.                                                                                      |
| Synthetic external organization | Public, reproducible fixture exercising different identity, selections and repository shapes. | Entirely synthetic data; catches hidden producer-organization assumptions.                                                                                 |
| Incompris LLC                   | Real second organization proving practical adoption outside the producer organization.        | Consumer-owned private intent, catalog, policy overlays, resolved locks, exceptions and evidence. Public summaries contain only explicitly admitted facts. |

Shared tools and contracts are consumed through exact compatible immutable artifacts. Incompris owns its identity/branding, policies, repository catalog, selected capabilities and final approvals. Its supported overlays and reviewed exceptions use the existing contract extension points. Any required generalization is fixed upstream in the relevant owner, then selected through a new compatible lock. Consumer-controlled execution credentials remain outside profiles, locks and public evidence.

The first real checkpoint selects **one existing repository privately** and proves plan → reviewed materialization → native validation → reviewed adoption → isolated observation. Retain local-preservation, no-op replay, one bounded compatible upgrade and exact rollback evidence. The public fixture also exercises unknown/incompatible selections, accidental `egohygiene/*` consumer assumptions and synthetic privacy canaries. Private repository identities, counts, paths, logs and credentials stay outside public platform artifacts.

One repository is the first checkpoint, not the full program exit. Hygiene43's real-consumer proof still requires **at least three materially different canary repository shapes**, applicable workspace/Aether context, quality/Identity/release integration, private Observatory visibility and Pace dry-run/convergence; its bounded knowledge integration follows available upstream interfaces. Concrete repositories are selected in the consumer's private adoption roadmap. Greenfield setup-speed proof remains Hygiene43's separate Wave6.

Schema/reference and synthetic-fixture preparation can proceed alongside the current foundation lanes. Actual Incompris adoption waits for its selected compatible released inputs and concrete private plan/review. The existing proposed I004 strategy and dependencies remain intact. The first foundation's bounded acceptance and the full cross-organization portability milestone stay distinct; a public synthetic pass cannot replace real Incompris acceptance.

This update names the intended pilot and its expected evidence. It contains no actual Incompris inventory, cutover or adoption result.

## Define what “finished” means

The first foundation is finished when one finite selected profile has:

1. An explicit contract/file list, owners, compatibility selection and local-extension rules.
2. Authoritative semantic checking for selected contracts, with missing/unsupported/stale/error cases preserved.
3. Deterministic guarded materialization, no-op replay, local preservation and demonstrated update/rollback.
4. One golden consumer and one materially different repository pilot, with exact source and supported runtime proof. Full organization portability separately requires the synthetic external and real Incompris acceptance above.
5. The actual distribution/install evidence required by that selected profile; source previews stay observe/preview where their owners require it.
6. Documentation and issue acceptance reconciled to actual evidence, plus a finite maintenance/support boundary.

This is an acceptance package, not a new semantic version for Empathy. Preserve its current universal requirements: README, LICENSE, `.editorconfig`, `.gitattributes`, `.gitignore`, Taskfile, ARCHITECTURE, Dependabot, Copilot instructions and `.mailmap`. Proposed Hygiene continuity obligations and optional provider projections have separate lifecycle status. Moving GitHub/provider-specific files out of the portable minimum requires an explicit versioned applicability decision; this proposal does not silently demote them.

After this, Identity/Mantle/Realm can enter maintenance for the selected supported profile while future capabilities remain on their own backlog. “Finished core” does not mean every research idea, platform, public kit or fleet rollout is done.

## Decisions to settle once

| Decision                                   | Recommended default                                                                                                                                                       | Existing owner/work                                        |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| Finite first foundation and support matrix | Select one existing compatible baseline and supported runtime; put optional expansions outside its exit criteria.                                                         | Hygiene strategy/I001, .github32, owner roadmaps.          |
| Contract ownership/composition             | Keep current owners and Empathy composition; fill Hygiene42's demonstrated reference/lock gap.                                                                            | Hygiene42/43; preserve I004's separate broader acceptance. |
| Provider-specific universal requirements   | Preserve current v3 consumers; review a portable core versus opt-in provider projection through a versioned migration.                                                    | Empathy63/79, Hygiene64/42.                                |
| Required-file work order                   | Reconcile/defer the remaining gitignore stages explicitly before starting held attributes implementation; record the later LICENSE contract scope in the existing ledger. | .github32, Empathy91.                                      |
| Release scope                              | Keep the broad release-system redesign/fleet migration parked. Treat any selected existing producer qualification/publication as a separately reviewed finite checkpoint. | .github20/32, Aether93/95, Mantle26 and other owner gates. |

No new approval, rights grant, enforcement promotion, source deletion or release publication is created by this document.
