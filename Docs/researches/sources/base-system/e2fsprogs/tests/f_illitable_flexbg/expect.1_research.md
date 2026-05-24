# Research: sources/base-system/e2fsprogs/tests/f_illitable_flexbg/expect.1

Source group: `group-001723-eb2c4cbeee31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_illitable_flexbg/expect.1`
- **Purpose**: Golden expected output for the *first* `e2fsck` run against a deliberately corrupted FLEX_BG filesystem image.
- **Important symbols/config**:
  - Detects descriptor corruption: `ext2fs_check_desc: Corrupt group descriptor`.
  - Recovery path includes backup descriptors and relocation prompt: `Relocate? yes`.
  - Specific relocation target appears: `Relocating group 1's inode table to 142...`.
  - Checksum repair flow: invalid group descriptor checksum fixed (`0x1cee` -> `0xf809`).
  - Exit behavior: `FILE SYSTEM WAS MODIFIED`, `Exit status is 1`.
- **Dependencies**:
  - `e2fsck` behavior/messages (including interactive yes-answers provided by test harness).
  - A crafted filesystem image with illegal inode table placement.
- **Integration role**:
  - Asserts that fsck follows the intended repair sequence and emits expected diagnostics when severe metadata corruption exists.
- **Risks**:
  - Message text is brittle across `e2fsprogs` versions/locales; small wording changes can fail test.
  - Hardcoded block/checksum values tie tightly to image internals.
- **Study notes**:
  - This is a “repair-needed” baseline: first pass modifies metadata, then restart and further fixes bitmap padding.

## `sources/base-system/e2fsprogs/tests/f_illitable_flexbg/expect.2`
- **Purpose**: Golden expected output for the *second* `e2fsck` run after repairs.
- **Important symbols/config**:
  - Only standard pass 1–5 checks.
  - Clean summary and `Exit status is 0`.
- **Dependencies**:
  - Same repaired image state produced by first run.
- **Integration role**:
  - Verifies idempotency/cleanliness: after one repair cycle, subsequent fsck should report no further fixes.
- **Risks**:
  - Also text-fragile if pass output formatting changes upstream.
- **Study notes**:
  - Paired with `expect.1` to validate transition from “corrupt+fixed” to “clean”.

## `sources/base-system/e2fsprogs/tests/f_illitable_flexbg/image.gz`
- **Purpose**: Compressed test fixture (`bar.img`) containing the intentionally malformed filesystem used by the test.
- **Important symbols/config**:
  - Binary gzip payload; not human-readable in this form.
  - Filename inside gzip header suggests source image name `bar.img`.
- **Dependencies**:
  - Decompression + test harness that mounts/feeds image to `e2fsck`.
  - On-disk metadata layout must match expectations in `expect.1`/`expect.2`.
- **Integration role**:
  - Canonical reproducible corruption source for this scenario (`illegal inode table` with FLEX_BG).
- **Risks**:
  - Fixture drift: any regeneration changes block numbers/checksums and breaks golden outputs.
  - Opaque binary makes review harder; corruption intent is not self-documenting without external setup scripts.
- **Study notes**:
  - If behavior changes, inspect/decompress image and compare superblock/group descriptor layout before updating expectations.

## `sources/base-system/e2fsprogs/tests/f_illitable_flexbg/name`
- **Purpose**: Human-readable test label: `illegal inode table with FLEX_BG`.
- **Important symbols/config**:
  - Encodes scenario focus: inode table placement violation under FLEX_BG feature usage.
- **Dependencies**:
  - Used by test framework for naming/reporting (exact harness linkage not shown here).
- **Integration role**:
  - Provides concise scenario identity across test listings/logs.
- **Risks**:
  - Minimal technical risk; only ambiguity risk if name diverges from actual fixture behavior.
- **Study notes**:
  - Useful anchor for mapping this test to related ext4 flex_bg descriptor/inode-table validation logic.

