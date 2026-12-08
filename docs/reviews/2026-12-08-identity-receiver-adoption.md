# Browser identity receiver adoption

Refs [organization #41](https://github.com/egohygiene/.github/issues/41),
[website #27](https://github.com/egohygiene/egohygiene.io/issues/27), and
[Relay #101](https://github.com/egohygiene/relay/issues/101).

The organization overview's approved Ego Hygiene browser pack adds resources
that the old native receiver correctly refuses. This candidate adopts the
reviewed Relay receiver in both existing intake seams: the review action pin
and the publisher's selected immutable owner-source/resource set. It changes
neither publisher authority nor the website/organization hosting boundary.

## Exact source and preserved selection

Relay `ae37eb55d30e26a6df590efc39a8edcfe579825a` supplies the narrow static
profile qualified in [Relay #197](https://github.com/egohygiene/relay/pull/197).
All eight required source/resource files are hash-bound in
[`organization-intelligence-selection.json`](../../publication/organization-intelligence-selection.json).
The explicit static-only Hygiene496 lock replaces the old shared-default lock
entry; its SHA256 is `c7ed36734d8474bb11e866286e159c5af13fae0d69d64884db9d9973f786fe32`.
The af9 public mirror remains unchanged. A private retained snapshot supplies
the native module, helper, lock, schemas and routes; the shared collector's
newer default is neither retained nor implicitly inherited.

The successful historical provider review remains `43637764378/1`, artifact
`14130741714`, producer `d5730066cf8645a927efcd6ff4f2170627bf4443` and the
original receipt/archive/manifest digests. Target `https://egohygiene.github.io/.github/`,
Hygiene `6aa97ae`, complete declaration, original assessment and every recovery
record remain unchanged. Old proof does not qualify a later source merely
because the later receiver accepts its bytes.

## Actual local qualification

The [machine record](2026-12-08-identity-receiver-adoption.json) binds the actual
clean immutable Relay/Hygiene checkouts and selected source hashes. Through
the publisher's unchanged retained-byte `owner_source` loader:

- New website producer `04dad54b3b8eb4a694a26b6e7f2b2e72b7f97ead`, manifest
  `3e48f0fb709f96701f5f120d993826aa7e7a2535742e8ed6a0ea5e90de0713cd`,
  passes full native validation and native CLI: 53 site files, 39 routes.
- Prior actual compatible producer `a40fa42bd4b012ad1f43b2f056a9434d94da2eaf`,
  manifest `c1ec2ce58acfab2eaa715dc47124de853387afb2e855461d0d332c984ba4203d`,
  passes the same checks: 44 site files, 39 routes.
- All three model presentation hashes are equal across these exports. Core
  retains the original December8 evaluation; Audit/Sanity retain their
  November13 source frame. Two actual Core repository rows, historical28
  directory entries and the current public30 inventory remain separate.
- Both native receipts state `publication: review-only` and
  `deployment_authorized: false`. No provider/run/attempt/upload receipt is
  invented for either local replay.
- The unchanged Hygiene36-surface registry/declaration validates through its
  selected retained-owner context. All11 existing publisher tests pass,
  including cache/helper/resource isolation and deployment/recovery denials.

Only the review action's full immutable `uses` SHA changes in its workflow.
The complete Pages workflow, publisher source, triggers, job graph, permissions,
environment, selected historical review and deployment guards remain exact.

## Remaining integration

Website [#172](https://github.com/egohygiene/egohygiene.io/pull/172) supplies the
visual overview/browser pack source. Its local sealed proof does not supply a
genuine new retained producer artifact or model-selection companion. Review
these coordinated source drafts, then obtain the actual retained-model export
and receipts before selecting and separately authorizing a published replacement.

The historical review archive's earlier404 remains unexplained; full selected
archive preparation is not claimed. Canonical custom-host/query compatibility,
live UI replacement, refresh/recovery, full accessibility/performance and broad
fleet adoption remain separate. No manual workflow was dispatched and no live
publication changed in this candidate.

Decision impact: reference the existing
[publisher boundary](../intelligence/organization-pages.md) and proposed
[ADR-0006](../decisions/ADR-0006-organization-intelligence-entrypoint.md).
ADR not required: this is an immutable receiver implementation upgrade within
the existing owner/host contract. No lifecycle disposition is changed.
