# Research: sources/desktop/kwin/autotests/integration/data/same serial number/edid2.bin

Source group: `group-010903-c6d7062baca5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/autotests/integration/data/same serial number/edid.bin`

- **Purpose**: Binary EDID fixture used by KWin integration tests (from path context: `autotests/integration/data/...`), representing one monitor identity/profile.
- **Important symbols/config**:
  - Contains standard EDID header bytes (`00 ff ff ff ff ff ff 00` visible in escaped form).
  - Human-readable monitor name string: `Odyssey G8`.
  - Human-readable serial-like descriptor string: `HCNX101474`.
  - Appears to include extension data blocks (non-base EDID data present after base block).
- **Dependencies**: Depends on whichever test-side EDID parser/consumer KWin uses in integration tests (likely output/monitor identification paths).
- **Integration role**: Acts as deterministic input for display identification logic; paired with `edid2.bin` to exercise behavior when two displays are very similar.
- **Risks**:
  - Binary fixture is opaque and hard to review; accidental corruption is easy.
  - If parser expectations change (EDID version/extensions), fixture may silently stop testing intended edge case.
- **Study notes**:
  - Diff against `edid2.bin` is the key to understanding the exact test condition.
  - Decode with an EDID tool (`edid-decode`) during deeper analysis to map all fields explicitly.

### `sources/desktop/kwin/autotests/integration/data/same serial number/edid2.bin`

- **Purpose**: Second EDID fixture for the same integration scenario directory; likely companion input to compare identification behavior.
- **Important symbols/config**:
  - Same apparent EDID structure/manufacturer/product profile pattern as `edid.bin`.
  - Same visible monitor name: `Odyssey G8`.
  - Different visible serial-like descriptor: `HCNX101559` (vs `HCNX101474` in `edid.bin`).
- **Dependencies**: Same EDID parsing/monitor-matching test pipeline as `edid.bin`.
- **Integration role**: Provides near-identical monitor metadata with at least one changed identifier field, enabling collision/disambiguation checks in output matching logic.
- **Risks**:
  - Directory name (`same serial number`) may not match obvious visible ASCII serial difference; actual tested “serial” may be a different EDID field than the descriptor string.
  - Without decoded field-by-field documentation, intent can be misunderstood by future maintainers.
- **Study notes**:
  - Perform byte-level diff and decoded-field diff (base serial number field vs descriptor serial string) to confirm what “same serial number” means in this test case.
  - Keep fixture provenance documented to avoid accidental regeneration changing subtle identity fields.

