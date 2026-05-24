# Research: sources/base-system/iwd/autotests/testMFP-Options/IWD-MFP0/main.conf

Source group: `group-003423-afd142cfd812`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iwd/autotests/testMFP-Options/IWD-MFP0/main.conf`

**Purpose**
- Test fixture config for an iwd autotest scenario (`testMFP-Options`) that forces Management Frame Protection (MFP/802.11w) behavior to a specific mode.

**Important symbols / configuration**
- `[General]`: iwd global config section.
- `ManagementFrameProtection=0`: explicitly disables MFP requirement/usage for this test profile.

**Dependencies**
- Consumed by iwd test harness and iwd config parser.
- Semantics depend on iwd’s numeric enum for `ManagementFrameProtection` in the target version.

**Integration role**
- Acts as one variant input (`IWD-MFP0`) in option-matrix testing, likely compared against other configs (e.g., different MFP values) to validate negotiation and policy behavior.

**Risks / caveats**
- Numeric config values are less self-documenting; meaning can drift if enum handling changes across iwd versions.
- If test environment/AP enforces PMF, this setting may cause expected connection failures; tests must assert the intended outcome.

**Study notes**
- Verify companion variants in the same test directory to map full expected behavior matrix.
- Cross-check iwd docs/source for exact meaning of value `0` in the tested release to avoid misinterpreting assertions.

