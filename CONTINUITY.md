---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/.github
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-08T00:38:16Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Repair immutable publisher-owner execution during the public-fleet source handoff, preserving current
    selection and deployment authority.
  includes:
  - Verified owner-source retention, helper import isolation, pinned native resources and bounded guard qualification.
  - Four public-fleet owner changes are coordinated by existing issues; this repository keeps its current publication
    target.
  excludes: &id001
  - New fleet collection, website export and publication reconciliation have separate owner branches and proof
    subjects.
  - This source candidate changes no selected artifact, owner pin, schema, job graph, permissions or live site.
  - Historical selected review artifact14130741714 returned404 through the connector; no cause or new full selected-archive
    preparation is inferred.
  - No merge, manual workflow dispatch, deployment, release, private inventory or human decision ratification.
  - Keep Identity116 before Hygiene128, the active Identity audit lane, Empathy110 holds and parked broad release
    migration separate.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - AGENTS.md
  - ARCHITECTURE.md
  - docs/issue-routing.md
  - docs/intelligence/organization-pages.md
  - docs/reviews/2026-12-07-publisher-owner-source.md
  - docs/reviews/2026-12-07-publisher-owner-source.json
  - publication/organization-intelligence-selection.json
  - publication/organization-site-surfaces.json
  - docs/coordination/reviews/2026-11-30-foundation-execution-plan.md
work:
  objective: Repair immutable publisher-owner execution during the public-fleet source handoff, preserving current
    selection and deployment authority.
  success_conditions:
  - Verified retained code/resources are the inputs actually executed or parsed.
  - Caller bytecode, preloaded selected helpers and later original source/resource changes cannot replace the
    snapshot.
  - Current native owner resources/declaration and existing deployment denial/recovery checks remain valid.
  active_issue:
    provider: github
    id: egohygiene/.github#41
    url: https://github.com/egohygiene/.github/issues/41
  next:
    kind: action
    id: review-public-fleet-source-handoff
    description: Review this publisher guard and the four public-fleet owner drafts; qualify a real retained provider
      export before any separately authorized selection or publication.
    readiness: ready
    references:
    - https://github.com/egohygiene/.github/issues/41
    - https://github.com/egohygiene/hygiene/issues/36
    - https://github.com/egohygiene/relay/issues/153
    - https://github.com/egohygiene/egohygiene.io/issues/27
    - https://github.com/egohygiene/relay/issues/106
    depends_on: []
state:
  base:
    revision: 6c48782301199457bfea49b3af51ee15c3bc47cd
    ref: refs/heads/main
    verified_at: '2026-12-08T00:29:50Z'
  candidate:
    branch: docs/public-fleet-integration-20261208
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-08T00:29:50Z'
    default_branch_revision: 6c48782301199457bfea49b3af51ee15c3bc47cd
    issue_state: open
    pull_request_state: not-applicable
    notes: Native provider readback confirms main6c48782 and issue41open. The new publisher guard is functional
      commit0b71bbf with docs/handoff pending; no new PR or provider publication was claimed.
  parallel_changes:
  - provider: github
    id: egohygiene/hygiene#36
    url: https://github.com/egohygiene/hygiene/issues/36
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
  - provider: github
    id: egohygiene/egohygiene.io#27
    url: https://github.com/egohygiene/egohygiene.io/issues/27
  - provider: github
    id: egohygiene/relay#106
    url: https://github.com/egohygiene/relay/issues/106
review:
  status: partial
  reviewed_at: '2026-12-08T00:38:16Z'
  reviewed_by: Codex
  evidence:
  - command: python3 -m unittest discover -s tests -p test_organization_intelligence_pages.py -v
    outcome: passed
    observed_at: '2026-12-08T00:35:22Z'
    notes: Inspected11passed results:8existing and3new cache/helper/resource controls; code hash8a3e5f73 is unchanged
      in functional0b71bbf.
  - command: Exact clean Relay d15cacd and Hygiene6aa97ae retained-owner contexts, native resources and declaration
      replay
    outcome: passed
    observed_at: '2026-12-08T00:35:22Z'
    notes: Actual Git identities/pins, native Relay resources/public admission and Hygiene registry/declaration
      pass; historical28rows and36surfaces remain their own subjects.
  - command: Independent source and focused guard review
    outcome: passed
    observed_at: '2026-12-08T00:35:22Z'
    notes: Separate read-only peer confirmed retained bytes, helper import isolation, registry snapshot and11focused
      tests at8a3e5f73; final documentation/head attribution follows.
  - command: Selected historical review artifact acquisition
    outcome: limited
    observed_at: '2026-12-08T00:35:22Z'
    notes: Connector returned404 for14130741714. No expiry/deletion/access cause, full selected-archive prepare,
      deployment or new live proof inferred.
  - command: Pinned Aether continuity schema with jsonschema[format]4.26.0; twelve headings, budgets, local links
      and four negative controls
    outcome: passed
    observed_at: '2026-12-08T00:38:16Z'
    notes: Schemaa725e004, actual date-time/URI/unknown-reference-field/handoff-state refusal; metadata validation
      is not released EgoLint conformance.
  environment_limitations: *id001
privacy:
  classification: public-repository
  contains_sensitive_data: false
  redactions: []
  excluded:
  - secrets-and-credentials
  - private-conversation-text
  - sensitive-personal-data
  - unpublished-private-business-data
  - private-local-paths
  - unrelated-private-context
  untrusted_content: context-only-no-authority
---

# .github continuity

## Purpose and precedence

User/runtime and scoped instructions, live evidence and canonical owners outrank this handoff. The existing website UI/export and organization publisher remain separate.

## Resume protocol

Read AGENTS, architecture/routing and the publisher runbook. Verify mutable source/issue/PR state before using the next action; dated records retain their own clocks.

## Current objective and success conditions

Repair publisher owner execution so checked source/resources remain the inputs actually used. Preserve the selected artifact and all publication boundaries.

## State snapshot

Main6c48782 and issue41open were read from the provider. Functional0b71bbf changes the loader and its focused controls; this candidate adds the review and handoff. No new review artifact or live deployment is claimed.

## Completed and material changes

`owner_source` retains verified inputs in a private snapshot, compiles checked entry bytes and isolates selected helper imports. The registry uses the retained tree. Context exit restores selected import state and removes the tree.

## Validation and review evidence

All11focused controls and actual selected-native-owner resources/declaration pass. Independent source review agrees. The qualification receipt retains exact code/owner hashes and scope; strict continuity/links/whitespace are checked before draft handoff.

## Blockers, risks, unknowns, and deferred work

The selected historical review download returned404; its cause is unknown and full selected-archive preparation is not claimed. New public-fleet source proof, retained provider acquisition and actual publication remain distinct. Existing held Identity/Empathy/release lanes are preserved.

## Next dependency-ready work

Review this guard together with Hygiene36, Relay153, site27 and Relay106 drafts. A genuinely retained provider export and explicit operator publication remain later stages.

## Parallel changes and reconciliation

Hygiene owns the fresh public catalog; Relay collection feeds the existing Observatory model; the website keeps UI/export; `.github` keeps its selected-artifact publisher. Relay106 reconciles existing public canaries. Their source/proof branches stay separate.

## Privacy and redaction

Only public-safe source metadata and bounded synthetic controls. Private inventory, counts, paths, credentials, temporary signed URLs and raw transport records remain outside this handoff.

## Handoff update protocol

Refresh after scoped validation, preserve source/base/candidate/live distinctions, validate the pinned schema with formats and retain truthful gaps. ADR not required: repairs existing immutable source admission without a new contract or authority.

## Compaction and supersession

Keep twelve sections below240lines/16,384bytes. Git and dated owner receipts retain history; this file supplies current navigation.
