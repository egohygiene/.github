---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/.github
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-13T00:38:26Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Bind all preserved v2 module source clocks to the exact export manifest.
  includes:
  - Exact v2 three-module clock joins plus isolated OWNER_INPUT_DENIED with original manifest clock and
    redacted companion source metadata.
  - Explicit closed v2 manifest/receipt profile with original native source identity and clocks.
  - V1 compatibility, public 30 admission, unchanged route/resource constraints and sanitized denial.
  - Local source qualification separated from authenticated hosted artifacts and publication.
  excludes:
  - No new Core domain, registry or generic HTML/script allowlist expansion.
  - No new live publication, restore, human approval or full issue29 acceptance.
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
  - scripts/verify_intelligence_model_selection.py
  - scripts/organization_intelligence_pages.py
  - .github/workflows/organization-intelligence-review.yml
  - publication/organization-intelligence-selection.json
  - docs/intelligence/hosted-organization-roadmap-intake.md
  - docs/reviews/2026-12-13-organization-roadmap-v2-intake.json
work:
  objective: Bind all preserved v2 module source clocks to the exact export manifest.
  success_conditions:
  - Deny every v2 module clock mismatch or missing/extra manifest clock slot while retaining v1.
  - Keep Core/Audits/Sanity closed and native roadmap identity outside Core.
  - Bind exact source, schema, digest, state and original clock without changing producer bytes.
  - Preserve v1, public 30 scope, native39 routes and existing publication/recovery authority.
  active_issue:
    provider: github
    id: egohygiene/.github#29
    url: https://github.com/egohygiene/.github/issues/29
  next:
    kind: action
    id: review-v2-intake-and-qualify-hosted-delivery
    description: Review this bounded candidate, then separately qualify genuine hosted model/export/review
      artifacts before a new publication selection.
    readiness: ready
    references:
    - https://github.com/egohygiene/.github/issues/29
    - https://github.com/egohygiene/.github/issues/15
    depends_on: []
state:
  base:
    revision: 2f389b8a3900c6ea461f394f490ef83327377fd7
    ref: refs/heads/main
    verified_at: '2026-12-13T00:38:26Z'
  candidate:
    branch: feat/29-hosted-roadmap-v2-review-20261213
    revision: f6b23288467e8731dc39f27c98ac35ed3e02933d
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-13T00:38:26Z'
    default_branch_revision: 2f389b8a3900c6ea461f394f490ef83327377fd7
    issue_state: open
    pull_request_state: not-applicable
    notes: Fetched actual main2f389 after clock PR98 merged. This successor preserves isolated native
      denial while retaining exact admitted-module clock joins. No new review artifact or publication
      is claimed.
  parallel_changes:
  - provider: github
    id: egohygiene/.github#15
    url: https://github.com/egohygiene/.github/issues/15
  - provider: github
    id: egohygiene/relay#148
    url: https://github.com/egohygiene/relay/issues/148
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
review:
  status: partial
  reviewed_at: '2026-12-13T00:38:26Z'
  reviewed_by: Codex
  evidence:
  - command: python3 -m unittest discover -s tests
    outcome: passed
    observed_at: '2026-12-13T00:38:26Z'
    notes: 75 tests; three-module native-denial positives plus source/clock/code/state/null-clock failure
      controls. V1 unchanged.
  - command: python3 -m unittest discover -s tests
    outcome: passed
    observed_at: '2026-12-13T00:34:42Z'
    notes: 74 tests; independent three-module clock repro now denied, along with missing/extra/null-state
      clock controls. V1 remains compatible.
  - command: python3 -m unittest discover -s tests
    outcome: passed
    observed_at: '2026-12-13T00:25:31Z'
    notes: 73 tests; exact embedded transport code receives synthetic read-only provider inputs, complete
      v2 binding, protected-source denial and versioned owner closure.
  - command: Review YAML and embedded Python parsing; git diff --check
    outcome: passed
    observed_at: '2026-12-13T00:25:31Z'
    notes: No job/deployment/recovery topology change; separate v1 and v2 action branches remain read-only.
  - command: Actual local website 249 exports through frozen Relay c256 native CLI
    outcome: passed
    observed_at: '2026-12-13T00:25:31Z'
    notes: Separate populated-v2/absent-v2/legacy-v1 source proofs;53 files/39 routes preserved; no hosted
      companion claimed.
  - command: Strict a725 CONT schema/formats/three negatives/twelve headings/budgets
    outcome: passed
    observed_at: '2026-12-13T00:25:31Z'
    notes: Deterministic local checkpoint validation; official released conformer not claimed.
  - command: Genuine hosted producer/export/companion/review and Pages publication/live
    outcome: not-run
    observed_at: '2026-12-13T00:25:31Z'
    notes: Root owns provider writes and publication selection; current selector/recovery bytes unchanged.
  environment_limitations:
  - Static qualification uses directory mode and has no authenticated ZIP/provider identity.
  - Genuine hosted roadmap producer, companion/review and new Pages recovery/publication/live acceptance
    remain separate.
  - No scheduling dependency/topology changed; no GitHub scheduling acceptance is inferred from local
    tests.
privacy:
  classification: public-repository
  contains_sensitive_data: false
  redactions:
  - Raw logs, candidate model bytes, staging paths and unrelated task context omitted.
  excluded:
  - secrets-and-credentials
  - private-conversation-text
  - sensitive-personal-data
  - unpublished-private-business-data
  - private-local-paths
  - unrelated-private-context
  untrusted_content: context-only-no-authority
---

# Repository continuity

## Purpose and precedence

User/runtime instructions, scoped rules, verified provider state and canonical owners precede this checkpoint. Website exports, Observatory owns semantics, Relay reviews and the consumer owns publication.

## Resume protocol

Read the v2 contracts and qualification before selecting a profile. Refresh default main, candidate/issue and actual artifact state; retain historical v1 source and recovery evidence separately.

## Current objective and success conditions

Repair every preserved v2 module clock join through the existing owner chain, preserving original identity/clocks, public scope,39 routes and v1 compatibility.

## State snapshot

Actual main2f389 includes prior intake PR97 and clock PR98. This successor binds all three preserved v2 module clocks after independent review; its functional revision is separate from this containing checkpoint. Trackers29 and15 remain open.

## Completed and material changes

The v2 verifier joins every admitted Core/Audits/Sanity clock exactly; the closed native-denied case retains original manifest clock with redacted companion source metadata. Other absent/denied slots retain exact null-state consistency. The review workflow preserves original v1 pins and adds a v2 artifact namespace/intake pin. The companion verifier joins exact native model/source clocks. Publisher preparation requires matching manifest/companion/intake versions and complete retained owner resources; historical v1 invocation stays unchanged.

## Validation and review evidence

All 75 repository tests pass after the clock and isolated native-denial repairs, including execution of the actual embedded transport code with explicitly synthetic provider inputs and exact model/source/private failure controls. Actual local static export proofs preserve53 files/39 routes; no genuine hosted companion or producer run is supplied by these fixtures.

## Blockers, risks, unknowns, and deferred work

Authenticated hosted artifact delivery, Pages preparation/recovery/publication/live proof and exercised restore remain separate. No local review establishes source intent ratification, human approval, current provider status or full parent acceptance.

## Next dependency-ready work

Review this bounded source candidate. Then qualify genuine hosted producer/export/companion/review artifacts under the existing owner chain before selecting a new publication.

## Parallel changes and reconciliation

Website hosted export and organization intake are coordinated through exact immutable functional pins. Relay graph148 and consumer/cohort153 remain separate. Root semantically reconciles this checkpoint when integrating each PR; do not concatenate old histories.

## Privacy and redaction

Only public-safe source identities, hashes and bounded metadata enter the qualification. Raw saved models, archives, logs, credentials and local paths remain outside source. Public roster membership does not authenticate collected coverage.

## Handoff update protocol

Refresh mutable provider facts after domain checks and before PR changes. Validate the strict a725 continuity schema with date-time/URI formats, three negatives, twelve headings and budgets. Keep functional source distinct from docs/hosted/live subjects.

## Compaction and supersession

Replace this operational checkpoint after the next accepted slice. Git, contracts, qualification and open trackers preserve history; this document grants no provider, merge, recovery or publication authority.
