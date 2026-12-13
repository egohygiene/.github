# Bounded restore admission diagnostics

Actual restore prepare-only
[49049691481/1](https://github.com/egohygiene/.github/actions/runs/49049691481/attempts/1)
at `bebd65d80267c6b37e60e48ac9ae3a90e5dd2f48` failed inside the native prepare
step after roughly 4.5 seconds. It produced no deployment; the deploy job was
skipped and current a9 remained unchanged. The original log reports only the
generic admission denial. Fresh exact producing-run/attempt/job metadata did not
establish a mismatch. The original transport/admission cause remains unavailable.
That first failure is preserved independently of later diagnostic observations.

Functional source `0bf48304fc298eaeaf1c113be29394c728d05283` adds bounded
restore-only phase diagnostics. A denied restore logs the existing generic
message plus a closed phase/category record. Phases distinguish current source,
owner and declaration admission; each recovery GET transport/response; run/job/
step/lifetime checks; archive digest/structure; old metadata/owners/inventory/
bytes; and final controller/handoff checks. A failed gh call may add only a
bounded numeric HTTP status and exit code. Unknown failures remain categorized
without exception text.

Raw stderr goes into a private temporary file. At most 8192 bytes are scanned for
gh's numeric HTTP-status marker and the temporary file is discarded. Raw stderr,
request URLs, signed redirects, paths, response bodies, credential values and
exception prose never enter the diagnostic or retained handoff. Publish-mode
generic denial stays unchanged.

Existing admission predicates are AST-identical across the 15 checked functions.
GET arguments, check behavior, timeout, restricted credential environment,
workflow/permissions, native owners, declaration and both operational selectors
remain unchanged. Current selector stays
`d218f69464355b772508b8c2c42112bcd6b30f78746953613d1405941642e3b3`;
recovery selector stays
`d19f14b1d91cb88f95b38689623432beae8b8208b5b73a4fa83bceae42872215`.

All 87 repository tests pass, including each of the five GET request categories,
bounded stderr scanning, protected marker redaction, the actual sanitized CLI
boundary and unchanged normal denial. Independent review found no material
issue. The positive local native restore replay still preserves 53 producer files,
54 old site files, 39 routes and exact old 841/21a5 metadata using the previously
documented fresh-metadata/genuine-ZIP adapter. That local replay does not reproduce
the hosted GITHUB_TOKEN transport. See the [dated source qualification](../reviews/2026-12-13-restore-admission-diagnostics.json).

After source review/integration, an instrumented hosted prepare-only observation
can identify the actual failed phase. Inspect that evidence before changing any
source, permission or admission rule. This diagnostic source does not establish
a cause, fix an evidenced transport defect, authorize an actual restore, or
supply restore/live/resume success. No speculative public operation follows
from its local tests.
