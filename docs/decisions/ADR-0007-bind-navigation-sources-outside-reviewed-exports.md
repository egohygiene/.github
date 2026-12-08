---
schema: egohygiene.architecture-decision/v1
id: ADR-0007
title: Bind navigation destinations independently of reviewed exports
status: proposed
date: "2026-12-07"
decision_scope: repository
visibility: public
owners: [egohygiene/.github]
issue: https://github.com/egohygiene/.github/issues/15
pull_request: null
related: [ADR-0003, ADR-0006]
supersedes: []
superseded_by: []
affected_repositories: [egohygiene/.github, egohygiene/relay, egohygiene/egohygiene.io]
affected_contracts:
  - egohygiene.github.organization-intelligence-pages-selection/v1
  - egohygiene.repository-dashboard-directory/v1
  - egohygiene.website.repository-publications/v1
implementation_status: in_progress
evidence: []
exceptions: []
approval: null
extensions: {}
---

# ADR-0007: Bind navigation destinations independently of reviewed exports

## Context

The organization receiver and publisher already select immutable verifier
sources and an authenticated review artifact. Relay's optional canonical custom
host support requires navigation authority from independently selected existing
owner files. A candidate export cannot authorize its own external destinations.
Directory, publication and model observations also retain separate clocks.

## Decision

Propose adding an optional closed navigation selection to the existing owner
controller: exact directory/publications source repository, revision, path,
retained local path and file hash, plus an explicit UTC assessment clock. The
review action and retained publisher verifier consume the same trusted committed
inputs outside downloaded candidate artifacts. The directory is the existing
owner projection; the publications file is an exact retained website source
file. No replacement registry or new destination policy is created here.

The publisher verifies and captures these bytes before artifact intake, then
passes them to the selected Relay native validator. Relay preserves public-first
admission and exact canonical path/query rules. Raw policy hashes and excluded
counts do not enter its public receipt. The existing retained controller
selection records their immutable provenance separately from public site bytes.

The navigation assessment does not change an older model `as_of`, original
publication observations, the historical selected artifact or its assessment.
Optional absence retains the previous native call. This record remains proposed
and grants no human ratification or deployment authority.

## Alternatives considered and rejected

- Read navigation declarations from the export: rejected because candidate
  bytes would grant authority to themselves.
- Permit all canonical-host child routes: rejected because a directory root
  alone proves no child surface adoption.
- Replace the selected historical artifact: rejected because verifier-source
  adoption and artifact/publication selection are separate review steps.

## Consequences and tradeoffs

The reviewed controller must update both native seams together and retain every
required Relay source/resource hash. Canonical link compatibility does not imply
endpoint availability, publication success, model collection or acceptance.
Current navigation observations may be assessed with older model data without
changing either clock. Existing publisher, transport, target, Hygiene
declaration, recovery and manual publication gates remain separately enforced.

## Implementation and evidence links

- [Review workflow](../../.github/workflows/organization-intelligence-review.yml)
- [Publisher controller](../../scripts/organization_intelligence_pages.py)
- [Existing owner selection](../../publication/organization-intelligence-selection.json)
- [Controller negative controls](../../tests/test_navigation_owner_selection.py)
- [Source qualification](../reviews/2026-12-08-connected-navigation-owner.json)

Source and local replay establish bounded compatibility, not new provider
execution or published cross-host behavior.

## Replacement or exit strategy

Omit the optional navigation object and action inputs to retain the previous
native call. Old artifact bytes, selections and recovery records stay intact.
Adopt future owner contract changes through an explicit reviewed immutable pin.

## Follow-up work

Review the qualified fresh 30-repository sealed export and both native seam
receipts. Any new artifact selection, publication and live recovery remain separate
maintainer-reviewed actions. ADR-0006 and upstream Relay ADR-0011 remain proposed.
