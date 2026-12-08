# Publisher owner-source execution qualification

The public-fleet handoff exposed an existing source-pin defect in the
organization publisher: `owner_source` checked Python source hashes and then
used a loader that could execute adjacent timestamp-valid bytecode. A controlled
local fixture reproduced execution of unchecked cached code while its declared
source still matched. This is a source-admission finding, not evidence that a
real publication was compromised.

The publisher now retains all checked owner code/resources in a private tree,
compiles the retained entry bytes, isolates selected helper imports, and keeps
that tree alive through validation. The registry also comes from that snapshot.
It restores the selected helper import state and removes the tree afterward.

Functional source is `0b71bbf1660e236684e5a7830cd115dcbbe08877`; the
[machine-readable receipt](2026-12-07-publisher-owner-source.json) binds the
runtime hash, subjects, owner pins and remaining limits. Observation timestamps
are UTC; the human review date is December 7 in America/New_York.

## Validation

- All eleven focused publisher tests pass, including three new source/cache/
  resource controls. The ordinary loader demonstrably executes the control's
  poisoned cache; retained-byte admission executes the verified source.
- Actual clean owner checkouts at the existing Relay `d15cacd` and Hygiene
  `6aa97ae` pins pass their native resource, public-admission, registry and
  declaration checks through the new snapshot. The unchanged declaration has
  36 surfaces. The selected historical public resource has 28 rows; it is not
  the separate freshly observed 30-repository public inventory.
- Existing exact-file, local-replay deployment denial, HTTPS, recovery and
  live-drift controls remain passing. Deployment/recovery workflow definitions,
  permissions, selected artifacts and owner pins are unchanged.

Run the focused checks with:

```sh
python3 -m unittest discover -s tests -p test_organization_intelligence_pages.py -v
```

The native connector returned 404 for selected historical review artifact
`14130741714` in this session. No expiry, deletion or permission cause is inferred,
and no full selected-archive preparation is claimed. The new fleet/UI source
qualification remains a separate subject; no previous clocks or provider IDs
are transferred to it. No workflow was dispatched or Pages deployment performed.

ADR not required: this localized fix implements existing immutable owner-source
admission under [the current publisher boundary](../intelligence/organization-pages.md).
It changes no owner, contract, publication authority or decision lifecycle.

Refs #41 and egohygiene/egohygiene.io#27.
