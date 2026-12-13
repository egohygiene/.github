# Hosted organization roadmap intake

The bounded source candidate for [issue29](https://github.com/egohygiene/.github/issues/29)
adds an explicit retained-models-v2 review path to the existing organization
artifact chain. Website source owns saved-model admission, rendering and export;
Observatory owns native roadmap semantics, Relay owns static review, and this
repository owns artifact selection and publication. The current public selector
and historical recovery bytes remain separate from this intake checkpoint.

## Exact contracts and joins

The review workflow preserves the original `static` and `retained-models`
profiles at Relay `97c9e9dc06e0fc1ed4a933db431b13954c8807cd`. The new
`retained-models-v2` profile invokes Relay
`c25644b6791078f8ff42d3b0168434d29c9552fd` with `export-profile: v2`.
Both paths use the existing 39-route profile and independent public 30
navigation sources; no new route registry, renderer or Core domain is created.

The transport admission checks the same exact successful public website
workflow/run/attempt/source and retained artifact metadata. Its new ordinary
artifact names are `organization-intelligence-static-v2-RUN-ATTEMPT` and
`organization-intelligence-model-selection-v2-RUN-ATTEMPT`. V1 names stay
unchanged. The review-only companion receipt v2 preserves the existing closed
Core/Audits/Sanity `modules` and adds a separate `organization_roadmap` object:

- `selection` carries the original source clock, authenticated producing-run
  provenance, selection state/code and native presentation digest/state.
- `model` exactly equals the export manifest's native roadmap binding: schema,
  version, input/presentation digests, state, original clock and Observatory owner.

The verifier compares every native binding field with the already Relay-verified
manifest. It independently authenticates public source membership using the
retained 30-repository inventory, enforces original-clock equality and rejects
crossed schemas, producer identities, digests or model states. Missing or denied
roadmap input remains explicit with null identity metadata. Public membership
does not mean collected, healthy or human-approved.

After the selected review archive and both receipt digests are authenticated,
`prepare_with_owners` selects only matching manifest/companion/intake v1 or v2
versions. V2 also requires the selected Relay owner closure to retain
`export-owner.v2.lock.json`, `organization-intelligence-export.v2.schema.json`
and `static-intake-receipt.v2.schema.json`. V1 keeps its historical native call
signature. No deployment/recovery job dependency or scheduling condition changes.

## Local qualification and remaining acceptance

Functional organization source `5df17acb89d59b7f8c222b96e4f580b923879601`
passes 73 repository tests. They execute the review workflow's actual embedded
transport code against explicitly synthetic read-only provider fixtures for all
three profiles, including crossed artifact namespace and private producer denial.
The companion fixtures cover original clocks, complete native bindings,
unavailable input, source mismatch and public 30 admission; protected source
rejection returns only sanitized stderr and writes no output.

The [qualification](../reviews/2026-12-13-organization-roadmap-v2-intake.json)
records separate actual local website populated-v2, absent-v2 and legacy-v1
exports accepted by Relay, preserving53 files / 39 routes and original clocks.
These directory proofs and synthetic companion tests establish no provider run,
ordinary hosted artifact or genuine hosted companion. The existing separate
Pages prepare, complete prior recovery, explicit publication and live byte/browser
verification remain future gates under [issue15](https://github.com/egohygiene/.github/issues/15).
No restore exercise, human approval or full parent acceptance is claimed.

## Three-module clock follow-up

Independent review found the initial v2 verifier joined the roadmap clock but
left Core, Audits and Sanity clocks unbound to `manifest.module_as_of`. Functional
source `381c38c03c5482f7b2bc9c88c64593be5f27a87f` repairs that v2-only gap:
each original clock must equal its exact closed slot, including null-state
consistency. V1 keeps its historical contract. All 74 repository tests pass,
including each module mismatch, missing/extra clock slots and a null admitted
clock; every negative writes no output. Genuine hosted review remains separate.

The native-denial follow-up at `f6b23288467e8731dc39f27c98ac35ed3e02933d`
keeps isolated `incompatible` / `OWNER_INPUT_DENIED` modules usable: the export
retains the original selected-input clock, while the denied companion redacts
source identity and clock. This one closed state requires an unavailable model,
a valid nonnull original clock and no healthy presentation. All other module
clock joins remain exact. All 75 tests pass, including every module's legitimate
native denial and source/clock/code/state/null-clock failure controls.
