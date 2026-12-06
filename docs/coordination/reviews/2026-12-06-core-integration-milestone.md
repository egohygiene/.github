# Foundation M1: a core ready for integration

The next milestone should be **a core we can integrate and use**, with a fixed scope and maintenance handoff. Most engines already exist. The next work is compatible composition, specific acceptance gaps and real consumer proof.

Status: proposal for the existing owners and issue queue. Source basis: the December 6, 2026 public census (03:50 EST: 30 repositories, 574 open issues and 49 PRs, captured while merges were in progress) and the merged [foundation audit/architecture](https://github.com/egohygiene/.github/pull/78). Later merge/closure receipts take precedence; refresh each issue before execution. No policy, release or adoption is activated by this plan.

## M1 — core ready for integration

Freeze one existing compatible baseline and one supported qualification path first; recommended default is Linux x86_64. Additional platforms and runtime profiles are selected work, not automatic prerequisites. Keep existing Empathy3/schema1.2 required files and owner boundaries.

M1 is finished when the selected core has:

1. A finite capability/file list, applicability, canonical owners, exact source/artifact selections and supported tool/runtime versions.
2. A reviewed consumer-profile/compatibility-lock seam under Hygiene42 that composes current Empathy/Holon/EgoLint interfaces and rejects incompatible or unknown required selections.
3. One frozen golden repository scenario through plan → review → guarded materialization → native/delegated validation, using the existing engines.
4. Proof of authored-file preservation, deterministic no-op replay, conflict refusal, one compatible update and exact rollback.
5. A selected Identity source/output interface and attributable execution/evidence handoff, with source, released artifact, actual adoption and human decisions recorded separately.
6. A short support/upgrade/rollback handoff. Put that selected core into maintenance; future capabilities keep their own scope.

M1 is a source-ready integration milestone. It does not claim every file family has new semantic coverage, every parent issue is closed, or the platform is released/adopted. Existing mandatory files stay mandatory; missing or unexecuted coverage never becomes a pass.

Identity should finish early, without making every ordinary contract depend on its full future Brand Kit. Identity80/82/88 are already closed. Identity170–174 is a source-qualified **PR stack** awaiting integration; planned target data, archives and a merged packaging workflow are not a published compatible release. Its remaining work stays under70/98/116. EgoLint87/88/89 were also closed as completed on December6 after the metadata capture; they leave the next-work queue.

## Next five issues

Start these bounded checkpoints next. Relay95 and Observatory24 reconcile or finish existing proof; the other three address the composition and golden-consumer seams. Work can proceed in parallel where its actual inputs are ready.

| Order | Existing issue                                                        | Concrete next result                                                                                                                                                        |
| ----- | --------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1     | [relay#95](https://github.com/egohygiene/relay/issues/95)             | Inspect a retained current journal artifact and its source/hash/coverage; reconcile the remaining original acceptance.                                                      |
| 2     | [observatory#24](https://github.com/egohygiene/observatory/issues/24) | Locate or finish hostile/multifield Search fixtures and exact contract validation.                                                                                          |
| 3     | [hygiene#42](https://github.com/egohygiene/hygiene/issues/42)         | Implement the first versioned consumer intent, compatible distribution lock and resolved-state seam over existing manifests; synthetic Organization/User and refusal cases. |
| 4     | [hygiene#64](https://github.com/egohygiene/hygiene/issues/64)         | Qualify the documentation/applicability resolver for one frozen Empathy pilot, preserving authored paths and generated ownership.                                           |
| 5     | [holon#32](https://github.com/egohygiene/holon/issues/32)             | Prove one canonical orientation-card profile through plan/materialize/validate, preservation, no-op, drift refusal, bounded update and exact rollback.                      |

## Ordered issue batches

Classification: **acceptance** = reconcile existing source/proof; **code** = a demonstrated interface or implementation gap; **artifact** = selected real distribution/runtime qualification; **consumer/human** = actual scoped adoption or an owner decision. A row is a bounded next checkpoint, not permission to close its entire parent.

### 2. Finish selected producer and composition seams

| Existing issue                                                    | Work type                 | Bounded result / exit                                                                                                                                                                                                                                           |
| ----------------------------------------------------------------- | ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [identity#70](https://github.com/egohygiene/identity/issues/70)   | acceptance                | Reconcile the remaining engineering/governance/recovery criteria after the packaging stack. Source qualification is separate from owner facts, creative approval and publication.                                                                               |
| [identity#98](https://github.com/egohygiene/identity/issues/98)   | artifact + consumer/human | Freeze the selected Identity source/output interface and bounded Brand Kit acceptance cut. Native source/output proof and genuine owner decisions retain their actual states; future components stay separate.                                                  |
| [identity#116](https://github.com/egohygiene/identity/issues/116) | artifact + consumer/human | Complete the existing Identity finish/dogfood/adoption program against its real acceptance. Packaging PR170–174 have source qualification and one Linux x86_64 local-candidate archive proof; neither merge nor planned target data proves a published release. |
| [egolint#29](https://github.com/egohygiene/egolint/issues/29)     | acceptance + artifact     | Reconcile current-v1 release-validator matrix and exact golden/self-consumer proof. Accepted source/runtime support is named; successor release model and product signing are separate.                                                                         |
| [holon#41](https://github.com/egohygiene/holon/issues/41)         | code + consumer/human     | Map the selected portable profile into existing resolver, owned plan/materialization and recovery. M1 proves the synthetic adapter; M2 proves real scoped consumers. Generic unmanaged-file takeover remains refused.                                           |
| [hygiene#128](https://github.com/egohygiene/hygiene/issues/128)   | code + consumer/human     | Prepare the Identity applicability/delegation design; activate only after the existing owner sequence. Inventory/design may proceed; requirement/materialize/validate/adopt rollout waits for Identity116.                                                      |

### 3. Prove one golden repository end to end

| Existing issue                                                  | Work type         | Bounded result / exit                                                                                                                                                                                        |
| --------------------------------------------------------------- | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [empathy#79](https://github.com/egohygiene/empathy/issues/79)   | acceptance        | Finish one source/blob/destination/consumer ledger unit and freeze minimum golden scenarios. No blanket deletion or requirement to graduate every historical incubation before the selected golden scenario. |
| [empathy#110](https://github.com/egohygiene/empathy/issues/110) | code + artifact   | Select one compatible EgoLint policy/catalog/wrapper/runtime and repair actual consumer drift. YAML-derived bootstrap, overlays and exact runtime evidence agree; source pins alone are insufficient.        |
| [relay#15](https://github.com/egohygiene/relay/issues/15)       | acceptance        | Reconcile the journal parent against qualified95 and its original intended coverage. Close only the parent requirements actually satisfied, not every possible provider/billing observation.                 |
| [relay#102](https://github.com/egohygiene/relay/issues/102)     | acceptance + code | Bind the Search renderer/consumer to the exact Observatory attributed-field selection. Real/legacy/unavailable attribution remains truthful; do not rebuild a competing index.                               |

### 4. M2: repeat the selected core in three independent consumers

| Existing issue                                                        | Work type             | Bounded result / exit                                                                                                                                                                                                                                             |
| --------------------------------------------------------------------- | --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [aether#77](https://github.com/egohygiene/aether/issues/77)           | code + artifact       | Parameterize only the context/agent projections selected by the portable core. Consumer-owned context and selected immutable Aether inputs; credentials/private bodies stay outside the profile.                                                                  |
| [observatory#17](https://github.com/egohygiene/observatory/issues/17) | code + consumer/human | Produce isolated attributed read models for each selected consumer. Stable identity/profile/catalog/distribution/repository revision and visibility agree; cross-consumer summaries require explicit admission.                                                   |
| [pace#24](https://github.com/egohygiene/pace/issues/24)               | code + consumer/human | Plan reviewed repository-sized adoption/upgrade proposals in one explicit namespace at a time. Wrong-consumer target refuses before writes; independent locks, exceptions and exact rollback stay scoped.                                                         |
| [realm#36](https://github.com/egohygiene/realm/issues/36)             | code + artifact       | Project a consumer-owned catalog into a workspace only if that capability is selected. No copied private catalog/context or implied universal container requirement.                                                                                              |
| [hygiene#43](https://github.com/egohygiene/hygiene/issues/43)         | consumer/human        | Record the initial one-real-canary-per-namespace checkpoint within the existing portability program. M2 does not close full I004/Hygiene43: preserve at least three materially different Incompris shapes, applicable integrations and separate greenfield Wave6. |

### 5. Parallel optional runtime artifact lane

| Existing issue                                              | Work type       | Bounded result / exit                                                                                                                                                                                                      |
| ----------------------------------------------------------- | --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [mantle#26](https://github.com/egohygiene/mantle/issues/26) | artifact        | Qualify the chosen exact-main producer/package/install/rollback and authenticated artifact. Source merge/contact-sheet proof is not a release receipt; no broad release-system redesign is resumed.                        |
| [realm#67](https://github.com/egohygiene/realm/issues/67)   | code + artifact | Consume the selected verified Mantle artifact in a thin real-interpreter startup adapter. Preserve argv, status/signals, noninteractive behavior and plain-shell recovery; actual image acceptance waits for the artifact. |

## M2 — initial three-real-consumer proof

After the selected interfaces and qualified inputs exist, prove one real canary in each of **egohygiene (Organization), incomprisllc (Organization), and szmyty (User)**. The synthetic Organization/User fixture is a separate failure/conformance harness, not a fourth or replacement real consumer. Concrete private candidates and receipts remain consumer-owned.

Each real instance uses the same selected core lifecycle: resolve → plan → review/apply → native validation → isolated observation → compatible update → exact rollback. It owns its identity, policy/catalog, supported overlays, lock, local state and approvals. Credentials are external execution inputs; bind the explicit consumer/repository/action before writes and credentials separately for provider actions. Account kind alone does not prove capability or access.

M2 means that initial three-canary proof is complete. **It does not close full Hygiene43 or I004**: retain at least three materially different Incompris shapes, applicable integrations, private observation/convergence and separate greenfield Wave6. Keep existing ORG-I001 foundations/evidence, I002 delivery, I003 control plane, I004 portability and I005 optional-research identifiers. Proposed I004 still depends on I002/I003; these milestones are coordination cuts, not a replacement strategy. Early schema/fixture work can proceed alongside core source lanes.

## Work order and limits that stay intact

- Identity116 → Hygiene128 shared requirement/activation → materialize/validate/adopt. Inventory and interface design can proceed earlier; do not silently start the held rollout.
- Under existing .github32, explicitly reconcile or defer the remaining gitignore boundary before starting held Empathy91 attributes implementation. Do not substitute generic file presence for new attribute/license/Identity semantics.
- Broad release-system redesign and fleet migration remain parked. Selected existing producer artifact qualification is a finite owner checkpoint; M1 source readiness cannot supply publication, signatures or consumer receipts.
- Mantle remains independently useful. Realm integration depends on the selected Mantle artifact only when that path is chosen; optional runtime/services/Nix/AI/OS/private-machine journeys do not expand M1.
- Empathy79 proceeds one provenance/destination ledger unit at a time. A golden proof does not authorize deleting all incubations or rewriting historical audit evidence.
- Reuse existing policy/catalog, materializer, validators, execution and read models. This plan adds no registry, schema engine, runner, approval framework or backlog platform.

## Review once, then execute

Confirm the finite core/support cut, exact compatible selections, one golden scenario and the separation between M1 source proof and M2 real adoption. For each checkpoint: inspect live issue/head → name the missing acceptance → implement or reconcile with its owner → run relevant checks → merge the bounded PR → close only satisfied scope → update the existing parent.

The intended result is one usable, supported core with fewer open acceptance tails. Optional ideas keep their own backlogs while applications start composing that core.
