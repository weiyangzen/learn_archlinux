# Research: sources/base-system/e2fsprogs/tests/f_ea_zero_size/expect.2

Source group: `group-001678-3ed647ed8f84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_zero_size/expect.1`

- **Purpose**: Golden output for the *first* `e2fsck` run on a deliberately corrupted test image (`f_ea_zero_size` case).
- **Important symbols/configuration**:
  - Detects: `Extended attribute ... value size (0) ... invalid` on inode `12`.
  - Repairs include:
    - `i_blocks` mismatch (`8` -> `0`) for inode `12`.
    - Clearing `EA_INODE` flag on regular inode `14`.
    - Reattaching unattached inode `14` to `/lost+found`.
    - Refcount fix for inode `14` (`2` -> `1`).
    - Block bitmap/free-block count corrections (`-13`, `46` vs `47`).
  - Ends with `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- **Dependencies**: Exact `e2fsck` diagnostic text/ordering; test harness that feeds default “yes” answers to prompts.
- **Integration role**: Validates that first pass both detects and fixes EA-related corruption and resulting metadata inconsistencies.
- **Risks**: Highly string-sensitive; output changes across `e2fsprogs` versions/locales can cause false failures.
- **Study notes**: This file documents expected repair cascade, not just primary EA error.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_zero_size/expect.2`

- **Purpose**: Golden output for the *second* `e2fsck` run after repairs.
- **Important symbols/configuration**:
  - Passes 1–5 complete with no reported errors.
  - No “filesystem modified” line.
  - `Exit status is 0`.
- **Dependencies**: Same `e2fsck` output contract and harness as `expect.1`.
- **Integration role**: Confirms post-repair filesystem consistency/idempotence (clean follow-up check).
- **Risks**: Same brittleness to text/version drift; if first-pass repair behavior changes, this may fail indirectly.
- **Study notes**: Together with `expect.1`, this encodes a two-phase invariant: “repair then clean.”

---

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_zero_size/image.gz`

- **Purpose**: Compressed test filesystem image containing crafted corruption scenario.
- **Important symbols/configuration**:
  - Binary gzip payload (`image.gz`), likely unpacked by the test framework before running `e2fsck`.
  - Must encode zero-size extended attribute state with EA inode involvement (per test name/expectations).
- **Dependencies**: `gzip` decompression and filesystem-check tooling in the e2fsprogs test pipeline.
- **Integration role**: Primary fixture driving deterministic repro of the EA corruption case.
- **Risks**: Opaque binary fixture is hard to review/maintain; corruption intent is implicit unless regenerated/documented elsewhere.
- **Study notes**: If behavior changes, inspect generated on-disk inode/xattr structures after decompression to verify fixture still matches test intent.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_zero_size/name`

- **Purpose**: Human-readable test label.
- **Important symbols/configuration**:
  - Text: `zero extended attribute size with ea_inode`.
- **Dependencies**: Consumed by test listing/reporting conventions in e2fsprogs test suite.
- **Integration role**: Names and categorizes the scenario exercised by `image.gz` + expected outputs.
- **Risks**: Minimal functional risk; ambiguity only if label diverges from actual fixture behavior.
- **Study notes**: Good quick index for mapping this case to EA-inode/xattr validation logic.

