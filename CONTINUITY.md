---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/.github
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-13T01:18:21Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Expose bounded restore failure phases without changing admission or selecting a speculative
    cause.
  includes:
  - Preserved actual prepare-only49049691481 failure with no deployment and unavailable original cause.
  - Closed restore-only phase/status diagnostics and private bounded stderr handling.
  - Unchanged admission predicates/GET/environment/workflow/owners/d218/d19 and positive local byte preservation.
  excludes:
  - No permission, source selection, native-owner, workflow scheduling or acceptance-boundary relaxation.
  - No actual diagnostic hosted result, restore/live/resume or cause inferred from local adapter tests.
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
  - scripts/organization_intelligence_pages.py
  - tests/test_organization_intelligence_recovery.py
  - publication/organization-intelligence-selection.json
  - publication/organization-intelligence-recovery-selection.json
  - docs/intelligence/restore-admission-diagnostics.md
  - docs/reviews/2026-12-13-restore-admission-diagnostics.json
work:
  objective: Expose bounded restore failure phases without changing admission or selecting a speculative
    cause.
  success_conditions:
  - Identify only closed source-owned failure phases and bounded numeric transport status without raw
    payload or credentials.
  - Preserve every existing admission predicate, GET/environment/timeout, workflow gate and operational
    input hash.
  - Keep first actual failure separate and require actual diagnostic prepare-only evidence before a cause
    or corrective rule change.
  active_issue:
    provider: github
    id: egohygiene/.github#15
    url: https://github.com/egohygiene/.github/issues/15
  next:
    kind: action
    id: observe-instrumented-hosted-restore-prepare
    description: Review/integrate diagnostics, then inspect the actual instrumented prepare-only failure
      phase before any evidenced corrective change or actual restore.
    readiness: ready
    references:
    - https://github.com/egohygiene/.github/issues/15
    - https://github.com/egohygiene/.github/actions/runs/49049691481
    depends_on: []
state:
  base:
    revision: bebd65d80267c6b37e60e48ac9ae3a90e5dd2f48
    ref: refs/heads/main
    verified_at: '2026-12-13T01:18:21Z'
  candidate:
    branch: fix/restore-admission-diagnostics-20261213
    revision: 0bf48304fc298eaeaf1c113be29394c728d05283
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-13T01:18:21Z'
    default_branch_revision: bebd65d80267c6b37e60e48ac9ae3a90e5dd2f48
    issue_state: open
    pull_request_state: not-applicable
    notes: Fetched actual mainbebd and inspected genuine run49049691481/raw jobs/log. Prepare failed with
      generic denial; deploy skipped. Root separately qualified unchanged currentA9 normal HTTP/browser.
      No actual instrumented result or restore is claimed.
  parallel_changes:
  - provider: github
    id: egohygiene/.github#29
    url: https://github.com/egohygiene/.github/issues/29
  - provider: github
    id: egohygiene/egohygiene.io#30
    url: https://github.com/egohygiene/egohygiene.io/issues/30
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
review:
  status: partial
  reviewed_at: '2026-12-13T01:18:21Z'
  reviewed_by: Codex
  evidence:
  - command: Actual first restore prepare49049691481/1 raw run/jobs/log inspection
    outcome: failed
    observed_at: '2026-12-13T01:18:21Z'
    notes: Native prepare generic denial after about4.5seconds; deploy skipped. Original exact request/guard
      cause remains unavailable.
  - command: python3 -m unittest discover -s tests
    outcome: passed
    observed_at: '2026-12-13T01:18:21Z'
    notes: 87 tests; five closed GET failure phases, bounded8KiB scan, protected marker redaction and
      sanitized CLI/unchanged normal denial.
  - command: AST admission-predicate/GET/environment/workflow/selector comparison and independent read-only
      review
    outcome: passed
    observed_at: '2026-12-13T01:18:21Z'
    notes: All prior require predicates across15functions and request/environment/timeout semantics unchanged;
      no material peer finding.
  - command: Positive local native restore replay with fresh metadata/exact genuine ZIP adapter
    outcome: passed
    observed_at: '2026-12-13T01:18:21Z'
    notes: Old841/21a5/54sitefiles/53producerfiles/39routes remain exact; this does not reproduce hosted
      token transport.
  - command: Strict a725 CONT formats/three negatives/headings/budgets and git diff --check
    outcome: passed
    observed_at: '2026-12-13T01:18:21Z'
    notes: Deterministic local checkpoint verification; no official conformance or cause claim.
  - command: Actual instrumented prepare-only failure phase, restore/live/resume
    outcome: not-run
    observed_at: '2026-12-13T01:18:21Z'
    notes: Root-owned separate evidence; actual restore stays blocked until cause/resolution is reviewed.
  environment_limitations:
  - Original generic hosted log cannot identify which request or admission predicate failed.
  - Local broker adapter success is not proof of hosted GITHUB_TOKEN transport.
  - Only closed phases/numeric statuses escape; raw stderr/URLs/paths/bodies/credentials are discarded.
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

User/runtime, scoped rules, actual provider evidence and canonical owners outrank this checkpoint. Diagnostics explain an observation; they grant no permission or admission change.

## Resume protocol

Read the preserved failed attempt and diagnostic source qualification. Refresh exact actual endpoint/run/artifact metadata, then inspect an instrumented prepare-only phase before naming a cause or changing a guard.

## Current objective and success conditions

Expose bounded restore-only phase/status diagnostics while preserving every admission predicate, GET/environment/timeout/workflow and both operational hashes.

## State snapshot

Actual main bebd contains the active restore selector. Run 49049691481 failed native prepare with generic denial, no deployment and unchanged current A9. Functional 0bf source is separate from this containing docs checkpoint; no actual instrumented result exists here.

## Completed and material changes

Restore prepare now tracks only closed phase categories and numeric HTTP/exit classifications from a private bounded stderr scan. Raw data and exception prose never enter public logs/handoffs. Publish-mode denial remains generic; no transport/admission rule is relaxed.

## Validation and review evidence

All 87 tests and independent review pass. Prior require predicates across 15 functions, GET/environment/timeout/workflow and d218/d19 remain unchanged. Positive local adapter preparation preserves old 841/21a5 and all 54 site bytes. Strict checkpoint checks pass; no actual cause is inferred.

## Blockers, risks, unknowns, and deferred work

The first actual failure remains unexplained. Actual instrumented prepare-only evidence precedes a corrective decision, and actual restore stays blocked. Local adapter success does not reproduce hosted GITHUB_TOKEN transport. Restore/live/resume and broad parent acceptance remain separate.

## Next dependency-ready work

Root reviews/integrates this bounded diagnostic source and observes exact prepare-only phase/status evidence. Read the actual relevant endpoint metadata before an evidenced correction or further public operation.

## Parallel changes and reconciliation

Normal current A9 HTTP/browser qualification is separately complete; this source does not alter that site or retime source inputs. Preserve first 49049691481 independently of later diagnostic runs. Root owns all provider writes and operational checkpoint reconciliation.

## Privacy and redaction

Only closed category strings and bounded numeric status/exit values are emitted. Temporary raw stderr, signed URLs, credentials, response bodies, paths and exception prose stay out of public logs/artifacts/source.

## Handoff update protocol

Refresh actual phase/endpoint facts before a repair claim. Preserve functional/containing/provider subjects, first failure, immutable d218/d19 and strict schema/formats/negative controls/headings/budgets.

## Compaction and supersession

Replace this diagnostic checkpoint after actual hosted observation or an evidenced fix. Git and dated qualification preserve history; local tests do not establish a hosted cause or restore success.
