# Research: sources/base-system/iwd/autotests/testMFP-Options/IWD-MFP2/main.conf

Source group: `group-003425-8871c33bd232`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iwd/autotests/testMFP-Options/IWD-MFP2/main.conf`

**Purpose**
- Minimal `iwd` config fixture for an autotest case (`testMFP-Options/IWD-MFP2`) that forces a specific Management Frame Protection (MFP/802.11w) policy.

**Important symbols / configuration**
- `[General]`
  - Global `iwd` daemon settings section.
- `ManagementFrameProtection=2`
  - Sets MFP mode to strict/required behavior (test fixture intent: enforce strongest MFP option in this test variant).

**Dependencies**
- Parsed by `iwd` config loader (`main.conf` semantics depend on iwd’s config schema).
- Coupled to the surrounding autotest harness in `autotests/testMFP-Options`, which likely compares behavior across multiple MFP option fixtures.

**Integration role**
- Acts as a deterministic input for the “MFP2” test scenario.
- Enables scenario isolation: this file changes only one policy bit, making outcome differences attributable to MFP mode selection.

**Risks / edge cases**
- If test AP/peer setup does not support required MFP, connection failures are expected and may be mistaken for regressions.
- Numeric mode (`2`) is terse; maintainers must know enum meaning from iwd docs/source, otherwise readability is low.
- Global section use means future unrelated defaults in `[General]` could unintentionally affect this test if added.

**Study notes**
- For complete interpretation, cross-check iwd documentation/source for exact enum mapping of `ManagementFrameProtection` values.
- Compare sibling fixtures in `testMFP-Options` (e.g., likely MFP0/MFP1 variants) to understand expected behavioral matrix.

