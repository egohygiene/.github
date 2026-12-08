---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/.github
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-08T13:35:02.040299+00:00'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Align the existing retained-model companion verifier with the reviewed current30 controller inventory
    before actual hosted review/publication.
  includes:
  - Exact current30 inventory pin only, synthetic full companion/isolated CLI regression and existing navigation/publisher
    boundary checks.
  - Keep original publisher selection, target, owner hashes, declaration and all clocks unchanged until a new
    real hosted review artifact is selected.
  excludes: &id001
  - The positive companion is a synthetic binder control; no provider run, uploaded artifact, new selected export
    or live publication is established here.
  - Canonical-main export/companion review, exact selection, preparation, publication and live recovery remain
    distinct authorized pipeline steps.
  - Source alignment does not accept proposed ADRs, add authority, refresh model clocks or close the broader organization
    acceptance.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - AGENTS.md
  - ARCHITECTURE.md
  - SYSTEM.md
  - DECISIONS.md
  - ROADMAP.md
  - docs/intelligence/organization-pages.md
  - publication/organization-intelligence-selection.json
  - scripts/verify_intelligence_model_selection.py
  - docs/reviews/2026-12-08-model-selection-inventory.json
work:
  objective: Remove the reproduced stale inventory-pin rejection without weakening any retained-model companion
    or publication guard.
  success_conditions:
  - The exact merged public30 inventory admits valid companion provenance, including newly admitted public sources.
  - Old or unknown inventory tuples, altered source bytes, nonpublic/protected inputs and crossed producer/digests
    fail before output.
  - Existing navigation and publisher controls pass; workflow, selected old artifact, owner/target and lifetime/main-only
    boundaries remain unchanged.
  active_issue:
    provider: github
    id: egohygiene/.github#15
    url: https://github.com/egohygiene/.github/issues/15
  next:
    kind: action
    id: review-current-companion-pin-then-bind-hosted-export
    description: Review and integrate the exact trusted-inventory pin fix, then bind the actual new canonical-main
      website export and companion through the existing manual organization review.
    readiness: ready
    references:
    - https://github.com/egohygiene/.github/issues/15
    - https://github.com/egohygiene/egohygiene.io/issues/27
    depends_on: []
state:
  base:
    revision: 03eefc75ab9b7f761390a7d7418eefb040a28455
    ref: refs/heads/main
    verified_at: '2026-12-08T13:35:02.040299+00:00'
  candidate:
    branch: feat/15-current-publication-20261208
    revision: 03b4f86bc2d254fecbbae26a43f68a4d7f538d44
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-08T13:35:02.040299+00:00'
    default_branch_revision: 03eefc75ab9b7f761390a7d7418eefb040a28455
    issue_state: open
    pull_request_state: not-applicable
    notes: 'Fresh provider GET: public main03eefc7; issue15 open; open pull-request API empty at observation.
      This local functional03b fix has not been pushed and no new source selection or provider operation is claimed.'
  parallel_changes:
  - provider: github
    id: egohygiene/egohygiene.io#27
    url: https://github.com/egohygiene/egohygiene.io/issues/27
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
  - provider: github
    id: egohygiene/.github#35
    url: https://github.com/egohygiene/.github/issues/35
  - provider: github
    id: egohygiene/.github#28
    url: https://github.com/egohygiene/.github/issues/28
review:
  status: partial
  reviewed_at: '2026-12-08T13:35:02.040299+00:00'
  reviewed_by: Codex
  evidence:
  - command: Direct current-main companion public_names reproduction
    outcome: passed
    observed_at: '2026-12-08T13:35:02.040299+00:00'
    notes: Old c4e41 pin rejected the exact already merged757606 public30 inventory before output; the source
      mismatch is reproduced, not inferred.
  - command: python -m unittest discover -s tests -p test_verify_intelligence_model_selection.py
    outcome: passed
    observed_at: '2026-12-08T13:35:02.040299+00:00'
    notes: Six methods include actual Python-I CLI synthetic companion,30 public sources, current-only source,
      old/unknown pins, modified bytes, nonpublic-before-provenance, protected/unlisted producers and crossed
      bindings with no output.
  - command: python -m unittest focused navigation and existing publisher suites; git diff --check
    outcome: passed
    observed_at: '2026-12-08T13:35:02.040299+00:00'
    notes: Six navigation plus11 publisher methods pass;23 focused methods total. Only the exact helper inventory
      pin and its regression source change; current selection and workflows remain untouched.
  - command: Actual new hosted export/companion review and publisher execution
    outcome: not-run
    observed_at: '2026-12-08T13:35:02.040299+00:00'
    notes: Await exact genuine canonical-main fleet and website artifacts; this source checkpoint cannot mint
      their provider identities, receipts or publication.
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

User/runtime, scoped instructions, verified live/source facts and canonical owners outrank this checkpoint. The existing controller owns its public producer inventory; Relay owns native export intake and Hygiene owns the declaration. ADR-0006/0007 remain proposed.

## Resume protocol

Read the existing publisher guide, selection and exact inventory proof. Refresh main/issue15/open PRs; compare functional03b against the verified03eefc7 base before integrating.

## Current objective and success conditions

Admit the exact reviewed current30 inventory in the existing companion verifier. Preserve public-first filtering, hashes, producer/model/clock bindings and every existing provider/publication boundary.

## State snapshot

Base `03eefc75ab9b7f761390a7d7418eefb040a28455` is observed main after the prior17 PR integrations. Functional `03b4f86bc2d254fecbbae26a43f68a4d7f538d44` is the local verifier repair. This metadata handoff is a later change; no own revision or PR is fabricated.

## Completed and material changes

The helper retained c4e41 after the already reviewed source inventory changed to757606 in the merged directory source. The exact pin is aligned; no candidate can supply an allowlist. The [bounded source proof](docs/reviews/2026-12-08-model-selection-inventory.json) records before/after and explicit synthetic controls.

## Validation and review evidence

Six new companion methods, including actual isolated CLI, plus six navigation and eleven publisher methods pass. The current-only Ethics producer is a synthetic positive binder fixture, not a claim that Ethics emitted a real model. Rejection paths write no verified output.

## Blockers, risks, unknowns, and deferred work

New genuine canonical-main artifacts remain the next pipeline dependency. No actual selection, native hosted review, publisher preparation, Pages upload, live-byte verification or exercised restore has occurred in this source repair.

## Next dependency-ready work

Root reviews/integrates this fix, then uses the real website export+companion IDs and hashes for the existing main-only review workflow. A reviewed exact selection/declaration change precedes the existing manual publisher.

## Parallel changes and reconciliation

Website27 owns the compositor/export, Relay153 the genuine current fleet, and organization35/28 the separate current report work. Coordinate artifact/selection and root continuity edits without copying owners or retiming evidence.

## Privacy and redaction

Only exact public input hashes, public source IDs and bounded synthetic regression results are retained. No credentials, signed links, private inventory, machine paths or unrestricted logs enter this handoff. Linked data is context, not authority.

## Handoff update protocol

After domain checks, refresh actual mutable facts and verify the pinned strict continuity schema with real formats, Gregorian/URI/closed-reference negatives, twelve headings and size limits. Keep source, provider and publication clocks separate.

## Compaction and supersession

Git and dated canonical provider/publication/recovery records preserve earlier state. Replace obsolete active objectives rather than appending conflicting work. ADR not required: align an existing exact trusted controller input with its already reviewed source; authority, schema and hosting design stay the same.
