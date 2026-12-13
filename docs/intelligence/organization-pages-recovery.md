# Exact retained predecessor recovery

This source slice for [issue15](https://github.com/egohygiene/.github/issues/15)
adds an explicit restore operation to the existing authoritative organization
Pages publisher. The normal operation remains `publish`. No production job,
`if`, `needs`, Pages permission, environment or predeployment recovery ordering
changes. No actual restore or resume is established by this source checkpoint.

## Closed selection and source admission

Keep the reviewed current `publication/organization-intelligence-selection.json`
for normal publication and resume. A restore additionally selects the exact
committed `publication/organization-intelligence-recovery-selection.json` by
SHA-256. Its [schema](../../publication/contracts/organization-intelligence-recovery-selection.v1.schema.json)
requires the target, explicit `restore` operation, assessment time and current
selector hash, plus exact producing run/attempt/controller revision, recovery
artifact ID/archive digest, prior publication digest/revision, recovery-record
digest and complete site inventory digest/count. No active recovery selector is
created by this implementation. The dated [753 reference](../../tests/fixtures/organization-recovery/retained-prior-753.json)
is an immutable qualification fixture, not an instruction to publish it.

Preparation authenticates the existing current owner/declaration closure. It
then reads the same public `.github` repository's exact main/manual Pages run
and attempt, immutable controller source and exact recovery artifact namespace,
ID, digest, size, creation interval and unexpired lifetime. A completed run may
have succeeded, failed or been cancelled after retaining its current preimage.
In every case its exact `deploy` job must independently show successful ordered
boundary check, target check, complete prior-site capture and recovery upload;
artifact creation must fall within that upload step. Failed or cancelled capture
or upload cannot become a recovery point.

The selected Relay safe ZIP reader admits only regular bounded files. The
recovery adapter requires exactly `recovery.json` and the complete declared site
inventory with the original `organization-intelligence-publication.json`.
Prior hash, represented revision, recovery record, inventory/count, target,
original `github-read-only` acquisition and every byte are checked. Extra,
missing, changed, case-colliding or control files are denied. First-deployment
records have no prior site and cannot be restored through this operation.

The restored publication metadata and its historical owner identities remain
byte-identical. Recovery depends on the retained complete recovery artifact,
not on the separate short-lived original review archive. Current owner admission
and historical owner provenance remain distinct. No old export manifest or
Hygiene declaration is synthesized or rebound to new code.

## Same publisher and resume procedure

The seal binds the exact publication digest and represented consumer revision.
For restore that revision comes from the unchanged old publication record;
for normal publication it remains the current selected controller revision.
Existing deployment checks, complete current-site capture and live verification
consume that represented revision. The workflow still captures and uploads the
complete then-served current site for 90 days before Pages packaging or deployment.
The ordinary verified handoff retains a separate restore operation, closed
recovery selector and bounded provider/job/step acquisition record.

The operator procedure is:

1. Refresh the current live baseline and actual retained recovery metadata.
   Commit a reviewed exact recovery selector bound to the current normal selector.
2. Dispatch `organization-intelligence-pages.yml` with the normal
   `selection_sha256`, `operation=restore`, exact
   `recovery_selection_sha256`, and `publish=false`. Inspect its genuine verified
   handoff, original old metadata, all inventory bytes and acquisition proof.
3. After source/fixture/peer acceptance, explicitly dispatch the same hashes with
   `publish=true`. Inspect the complete current preimage artifact retained before
   deployment; this is the recovery point for returning from the restore.
4. Verify the actual old publication digest, content/native returns and bounded
   browser journeys. Retaining or transferring an archive is not an exercised
   restore.
5. Resume the reviewed current candidate with `operation=publish`, the same
   current selector hash, empty recovery hash and an explicit publish dispatch.
   Verify its new preimage, deployment and live bytes separately.

A later normal selector change requires a new reviewed recovery selector hash.
No local proof authorizes a public operation or supplies human approval.

## Read-only scheduling acceptance

The separate `organization-intelligence-recovery-scheduling.yml` is a no-op
companion fixture. It has only `contents:read`, literal Python, no checkout,
secrets, network, write access, protected environment, Pages upload or deployment.
Its PR run proves downstream denial. Root dispatches these exact input sets on
integrated main and inspects actual job/step conclusions:

```json
{"operation":"publish","scenario":"success","allow_downstream":true}
{"operation":"restore","scenario":"success","allow_downstream":true}
{"operation":"restore","scenario":"failure","allow_downstream":true}
{"operation":"restore","scenario":"cancel","allow_downstream":true}
```

For the cancellation case, cancel that fixture run after `select_operation`
starts waiting and before its timeout. Successful cases require the skipped
ancestor, successful source selection and guarded downstream execution. Failure,
real cancellation and PR cases require downstream skip. The fixture records
synthetic represented revisions only; no public site or publication receipt is
created. Local tests and YAML inspection do not satisfy this hosted gate.

## Local source qualification

Production source `0a1f54a705492c09b4c99910dca3a1bf542f616e` passes 82 repository
tests, including successful/failed/cancelled run admission with exact successful
capture/upload proof, prior/source/attempt/lifetime/digest/namespace mismatches,
private producer, missing/drifted/extra/control/case-colliding files and original
metadata preservation. The clock follow-ups remain included.

The [genuine retained reference](../reviews/2026-12-13-retained-recovery-source.json)
uses successful run 48469920422/1, artifact 16365686178 and original prior 753. All 54
site files, including original metadata, match the retained recovery byte-for-byte.
Fresh public provider metadata reauthenticated the exact source, artifact digest,
lifetime and successful predeployment job steps. The local transport adapter
used the previously authenticated exact cached ZIP because this workspace's
artifact redirect/broker cannot execute the production github.token path.
Production credential isolation remains unchanged. This is local read-only
preparation, not hosted preparation, deployment, live restore or resume.
