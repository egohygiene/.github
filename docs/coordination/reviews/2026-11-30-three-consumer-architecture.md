# One foundation, three independent consumers — proposal

Status: public-safe advisory proposal; read-only source analysis on 2026-11-30. No schema, implementation, lifecycle, approval, release, adoption or provider state is changed by this note. The three namespace names below are the user's selected scope; this note contains no private repository identities, counts, paths, logs or account inventory.

**The shared foundation supplies contracts and tools; each namespace supplies its own intent, identity and state.** The forcing function is account-kind neutrality as well as organization neutrality. Ego Hygiene and Incompris LLC are Organization namespaces; the personal namespace is a User namespace. All three are real consumers. A synthetic external fixture remains a separate public test case. A personal consumer must not need a GitHub Organization to use the foundation.

## Existing implementation and the remaining seam

- Existing [Hygiene #42](https://github.com/egohygiene/hygiene/issues/42) owns consumer intent, compatibility/distribution lock and local resolved-state boundaries. Its captured body names Ego Hygiene, the synthetic organization and Incompris as its three reference entries. Supporting the actual personal namespace is a **proposed extension under that existing work**, not a claim that the issue or schema was already amended.
- [Hygiene #43](https://github.com/egohygiene/hygiene/issues/43) retains its full reusable-platform program. Incompris proof requires at least three materially different canary repository shapes and the listed applicable integrations. One first canary per real namespace does not satisfy that entire program; greenfield-speed proof remains separate Wave 6.
- Empathy at `3da38a4a6b715ee240edad9c27363f1085cea108`, `foundation/catalog.json`, is foundation 3.0.0/schema 1.2.0. Holon at `569262f64373e73a4caca766a244e0922d95fc0c` provides foundation manifest 1.0.0 and guarded materialization. EgoLint at `dcd4fc2e91c72e7bdafc002f2e5e55ab7e58478e` provides repository-contract envelope1 and focused semantic validators. These are implemented source seams; the audit did not establish published releases for these three repositories.
- [Empathy’s repository schema](https://github.com/egohygiene/empathy/blob/3da38a4a6b715ee240edad9c27363f1085cea108/schemas/repository-foundation-manifest.v1.schema.json) and [Holon’s repository schema](https://github.com/egohygiene/holon/blob/569262f64373e73a4caca766a244e0922d95fc0c/schemas/foundation-manifest.v1.schema.json) already accept generic `owner/name` repository coordinates. They do not require a GitHub Organization and contain no inspected `owner_kind` field. Higher-level account-kind and provider-capability modeling is the demonstrated design gap; personal repository names are already representable.
- Producer coordinates such as Empathy's `owner: egohygiene/empathy` legitimately identify upstream source. They must not be confused with a restriction on consumer identity.

## Architecture diagram

```mermaid
flowchart TB
  U["Shared immutable upstream artifacts<br/>Hygiene policy/contracts; Aether protocols; Identity semantics<br/>Empathy composition; Holon/EgoLint/Relay tools; selected Mantle/Realm"]
  D["Compatible distribution selection<br/>semantic IDs → exact artifacts/contracts/digests<br/>Hygiene #42 proposed boundary; existing owner semantics"]
  U --> D
  E["Ego Hygiene / egohygiene<br/>GitHub Organization<br/>own identity, policy, catalog, extensions, lock, approvals"]
  I["Incompris LLC / incomprisllc<br/>GitHub Organization<br/>own identity, policy, catalog, extensions, lock, approvals"]
  S["Personal / szmyty<br/>GitHub User<br/>own identity, policy, catalog, extensions, lock, approvals"]
  F["Separate synthetic public fixture<br/>Organization + User cases; hostile controls<br/>contains no private consumer data"]
  D --> E
  D --> I
  D --> S
  D -. public conformance .-> F
  E --> R["Same existing pipeline, separately scoped per consumer<br/>resolve → Holon read-only plan → review"]
  I --> R
  S --> R
  R --> B["Bind explicit consumer, repository and action before writes<br/>provider actions also bind separately supplied credentials<br/>wrong target/account/capability refuses"]
  B --> M["Holon guarded apply → EgoLint + owner validation"]
  M --> X["Relay: selected execution and retained evidence"]
  X --> P["Pace: reviewed repository adoption / upgrade / rollback"]
  X --> O["Observatory: isolated attributed read models"]
  P --> O
  O -. explicitly selected visibility only .-> V["Optional portfolio view<br/>no merged canonical intent or mutation authority"]
```

One implementation serves independently resolved consumer profiles. The diagram compresses three executions into one pipeline node; it does not pool their credentials, private intent, approvals or evidence. Schema/reference design and synthetic preparation can run in parallel with core source work. Actual adoption requires the selected compatible inputs and consumer review.

The consumer profile owns stable semantic identity independently of display names and provider coordinates; identity/branding; policy applicability; repository-catalog reference and visibility; selected capabilities; supported local extension points; exceptions; and approval boundaries. Each consumer retains its resolved lock, materialization/adoption state and exact rollback target. The shared distribution owns compatibility references to existing producers, not consumer catalogs or private policy.

For Hygiene #42's schema evolution, consider a provider binding with GitHub owner coordinate, `User`/`Organization` kind and declared/detected capability requirements. These are **candidate concepts and example values, not implemented field names or a new normative schema**. The semantic consumer ID must survive a provider rename, move or additional provider. A provider kind alone never proves a feature, plan, token permission or current capability is available. Ownership, provider support and the current integration’s ability to inspect or change a feature are separate facts. An inaccessible protection rule is unknown, not evidence that protection is absent.

Capability requirements and provider defaults resolve separately. A selected required capability that the provider cannot support must return an explicit unsupported/unavailable diagnostic. An unselected optional capability may be not applicable only through the reviewed applicability rules; silently dropping it is not a passing result. Organization-only mechanisms can have a supported repository-level alternative where the owner contract defines one. Never invent a User-to-Organization emulation or require a new Organization to make a fixture pass.

Execution credentials remain outside profiles, distribution locks, generated artifacts and public evidence. Before any mutation, bind the reviewed plan to its consumer identity, exact repository coordinate, local root and action. Provider mutations additionally bind the expected provider owner/kind and action to the separately supplied execution credential's authorized target; local-only checks do not require provider credentials. A credential with access to multiple namespaces does not select a target. Mismatch or ambiguity must stop before writes. Re-read actual target identity/capabilities where provider adapters require it; do not infer access from a successful organization-list call or its empty result.

## Contract checklist for the selected finite profile

1. Declare the bounded required file/capability inventory, owners, supported runtimes/provider features, lifecycle and exact acceptance stages. Preserve current Empathy 3 universal obligations until an explicit versioned applicability/migration decision changes them.
2. Keep capability ID, producer coordinates, schema/profile/catalog version, implementation revision and released artifact identity distinct. Pin literal source paths and digests; no implicit default-branch resolution.
3. Use Hygiene applicability, Empathy 3/schema1.2 composition and Holon's existing required/default/allowed capability resolver. Supported overlays cannot weaken required floors or create conflicting writers.
4. Record one owner per file or managed region, consumer-authored sections, exact overlay order/hashes, conflict behavior and adoption/migration path. [Holon’s materializer](https://github.com/egohygiene/holon/blob/569262f64373e73a4caca766a244e0922d95fc0c/docs/materialization-engine.md) refuses generic v1 adoption of existing unmanaged files even when bytes match; use the reviewed family-specific migration interface, never blanket takeover.
5. Delegate family semantics to canonical owners. EgoLint envelope presence/kind/mode/markers are separate from Git behavior, license/rights facts, native Identity source/output validation or actual provider protection.
6. Keep check-only validation separate from explicit tool acquisition, generation, repair, publication and credential-bearing execution. Qualify supported runtime/tool versions before invoking the checker.
7. Give profile/lock/projection/evidence each its actual revision, lifecycle, privacy/freshness and source attribution. Preserve missing, unknown, unsupported, unavailable, stale, incompatible, deprecated, execution-error, partial and rollback outcomes.
8. Keep local private catalogs, context, credentials and raw logs in the consumer boundary. Public evidence is an explicit admitted projection, tested with synthetic privacy canaries; the public fixture contains no redacted private inventory.
9. Prove deterministic plan/output, no-op replay, preserved local content, conflict refusal, compatible upgrade and exact guarded rollback for the bounded selection.
10. Reconcile the existing owner issue acceptance and release/support boundary. Human creative, legal, policy and release decisions retain their actual states; software success never supplies them.

## Cross-consumer conformance acceptance matrix

Every cell is **planned / unverified in this review**. The columns are proof locations, not permission to publish private source. Synthetic failure controls exercise both account kinds; actual private receipts stay consumer-owned.

| Acceptance                               | Ego Hygiene Organization                   | Incompris Organization                        | Personal User                                                   | Separate synthetic fixture                                                                           |
| ---------------------------------------- | ------------------------------------------ | --------------------------------------------- | --------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Stable identity and repository selection | Own ID/catalog/profile                     | Own ID/private catalog/profile                | Own ID/catalog/profile without Organization dependency          | Alternate semantic IDs and owner moves; no implicit `egohygiene/*` consumer                          |
| Same upstream selection                  | Exact compatible shared producer artifacts | Same selected interface; independent lock     | Same selected interface; independent lock                       | Clean checkout resolves identical selection; incompatible/unknown/stale input refuses                |
| Applicability and provider capability    | Required/optional/default rules explicit   | Independent policy/extensions/exception rules | User-supported selection; Organization-only mechanisms explicit | Missing required feature refuses; optional omission follows owner applicability                      |
| Structure and owner semantics            | Envelope plus selected native validators   | Same checks against own intent                | Same checks against own intent                                  | Presence-only invalid content cannot pass semantic checks                                            |
| Non-destructive lifecycle                | Local preservation/no-op/update/rollback   | Local preservation/no-op/update/rollback      | Local preservation/no-op/update/rollback                        | Drift, overlapping writer, unmanaged takeover, malicious path and stale-base refusals                |
| Target/credential isolation              | Explicit Organization target binding       | Explicit Organization target binding          | Explicit User target binding                                    | All six directed wrong-consumer pairings refuse before write; ambiguous/missing binding also refuses |
| Privacy and evidence                     | Actual source/stage attribution            | Private receipts, admitted summary only       | Private receipts where applicable, admitted summary only        | Synthetic privacy markers never enter a public output; read models remain isolated                   |
| First real checkpoint                    | One selected existing canary               | One privately selected existing canary        | One selected existing canary                                    | Replayable public account-kind and hostile controls; does not replace real adoption                  |

Unknown capability observations remain unverified until observable evidence is available; they cannot pass by assumption. The same semantic checks apply to a capability selected by all three; each consumer's unrelated optional capabilities do not have to match. Locks share upstream artifact identities where compatible, not consumer-specific resolved content. A portfolio view can aggregate admitted summaries without changing independent intent or authorizing writes.

## Finite roadmap and completion gates

| Gate                            | Bounded result                                                                                                                                                               | Existing owners                                                                                  | Exit / limit                                                                                                                                                   |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0 — freeze core acceptance      | One selected inventory, applicability/support matrix and exact source/release distinction; map three real consumers and separate fixture                                     | Hygiene #42; Empathy composition; existing .github #32 work order                                | Reviewable scope; no new platform, backlog engine or silent version change                                                                                     |
| 1 — portable seam preview       | Versioned proposed profile/distribution/resolved-state relationship; document compatibility with current repository manifests; synthetic Organization/User and refusal cases | Hygiene #42; Holon #41; relevant existing Aether #77/Realm #36/Pace #24/Observatory #17 handoffs | Source/synthetic proof can proceed alongside current core lanes; preserve proposed status and existing I004 edges                                              |
| 2 — selected distribution ready | Qualified immutable producer artifacts for only the frozen selection, owner validators and supported runtime; explicit acquisition/install/update/rollback evidence          | Each existing canonical producer and release owner                                               | Source preview is not a release; existing current stable artifacts qualify only their actual capabilities; unselected runtime/site/knowledge services excluded |
| 3 — three-namespace core proof  | One first canary in each real namespace through plan/review/materialize/validate/adopt/observe; complete the matrix with isolation, no-op, upgrade and rollback receipts     | Each consumer; Holon/EgoLint/Relay/Pace/Observatory                                              | One bounded shared core proved in all three; consumer-specific exceptions or unsupported features explicit; public evidence admitted separately                |
| 4 — core maintenance handoff    | Supported selection and version policy, owner issue evidence, upgrade/rollback procedure and finite regression fixtures                                                      | Existing owner roadmaps/continuity                                                               | Core may enter maintenance; new optional capabilities have separate scope instead of expanding the completed core                                              |
| Separate I004 completion        | Preserve Hygiene #43 Waves 1–7, Incompris' at-least-three-shape proof and its applicable integrations; separate Wave 6 greenfield-speed proof                                | Hygiene #43 and existing consumers/owners                                                        | Gate 3 is an initial checkpoint, not automatic Hygiene #43 or I004 completion                                                                                  |

This roadmap proposes a reviewable bounded three-namespace core milestone. It does not move or renumber ORG-I004 or replace its proposed prerequisites ORG-I002 and ORG-I003. Earlier schema/synthetic preparation remains independent; actual distributed adoption waits for its selected artifacts and review.

## First implementation batch, using existing issues

1. **Hygiene #42:** publish the missing versioned consumer/distribution/resolved-state boundary and proposed account-kind/capability relationship. Reuse specialist schemas; do not create another registry.
2. **Holon #41 + Empathy composition:** map consumer intent into existing repository manifests/required-default-allowed resolution and owned materialization. Do not assume the current whole-repo3.0 catalog automatically works with a focused gitignore adapter still pinned to1.1.
3. **Existing EgoLint and specialist validation work:** fill the selected semantic coverage gaps by delegation. Presence-only structure cannot satisfy Identity v1, Git attributes or license semantics. Keep .github #32's held file-family sequence intact.
4. **Existing Relay/Pace #24/Observatory #17 boundaries:** make target/credential bindings and attributed isolated consumer state part of the selected execution proof. Extend adapters/read models; do not add a new runner, convergence engine or dashboard registry.
5. **Existing Aether #77/Realm #36 and producer release gates:** parameterize selected context/workspace projections and qualify actual released inputs only where the frozen profile uses them. No universal dependency on Docker, act, GPU, Nix, cloud, full Brand Kits or knowledge services.

The [organization audit](2026-11-30-foundation-audit.md), [owner architecture](2026-11-30-foundation-architecture.md) and [execution plan](2026-11-30-foundation-execution-plan.md) retain the broader source and work-order context.

Evidence basis for this proposal: inspected captured public Hygiene #42/43 bodies, current public audit/architecture/dependency documents and exact current public Empathy/Holon/EgoLint source snapshots. Companion read-only namespace audits are retained privately; their inventories and canary recommendations are excluded here. No consumer adoption or released-artifact qualification was performed.
