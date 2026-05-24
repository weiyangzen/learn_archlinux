# Research: sources/base-system/e2fsprogs/tests/f_extent_int_bad_magic/expect.1

Source group: `group-001691-2be4c52bc042`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_magic/expect.1`
- Purpose: Golden output for the **first** checker run on a corrupted test image, where repairs are expected.
- Important symbols/config:
  - `Inode 12 has an invalid extent node (blk 1295, lblk 0)` identifies the core corruption scenario.
  - Extent-tree repair prompts and accepted answers: `Clear? yes`, `Optimize? yes`, `Fix? yes`.
  - `i_blocks is 712, should be 0` validates inode block-accounting correction.
  - Massive `Block bitmap differences` and free-block count fixes verify allocator metadata reconciliation.
  - Terminal assertions: `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- Dependencies: Depends on checker output text stability and on the paired corrupted image content.
- Integration role: Acts as regression oracle for “repair pass should detect + fix bad internal extent magic and related accounting damage.”
- Risks:
  - Highly brittle to wording/order changes in checker diagnostics.
  - Long bitmap diff line is noisy and can cause false failures on minor formatting changes.
- Study notes: This file encodes not just detection, but full repair side effects (extent tree + bitmaps + free counts), so it’s broader than a single-error assertion.

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_magic/expect.2`
- Purpose: Golden output for the **second** checker run after fixes, expecting a clean filesystem.
- Important symbols/config:
  - Passes 1–5 complete with no repair prompts.
  - Final summary remains `1090/2048 blocks`.
  - `Exit status is 0` confirms post-repair consistency.
- Dependencies: Requires first-pass fixes to have been applied correctly to the same image state.
- Integration role: Idempotence/cleanliness check; ensures corruption is fully resolved and not re-reported.
- Risks:
  - Also output-format fragile.
  - If upstream checker adds benign messages, this strict expectation may fail.
- Study notes: Together with `expect.1`, this forms a two-phase contract: “dirty-and-fixed” then “clean-and-stable.”

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_magic/image.gz`
- Purpose: Compressed test filesystem image containing the crafted corruption case.
- Important symbols/config:
  - Binary gzip payload; not human-readable in this form.
  - Test name/context implies bad magic in an internal extent structure under `metadata_csum`.
- Dependencies: Consumed by the test harness and checker binary; exact bytes are critical to reproduce expected diagnostics.
- Integration role: Primary fixture that drives both expected transcripts (`expect.1` and `expect.2`).
- Risks:
  - Opaque binary makes review/debug harder.
  - Fixture drift (regeneration with different tool/version) can invalidate expectations.
- Study notes: If deeper analysis is needed, decompress and inspect with filesystem/debug tools; current snippet alone supports only role-level inference.

### `sources/base-system/e2fsprogs/tests/f_extent_int_bad_magic/name`
- Purpose: Human-readable short description of the scenario.
- Important symbols/config:
  - `bad magic number in internal extent (metadata_csum)` names error type + feature context.
- Dependencies: Used by test metadata/reporting layers for identification.
- Integration role: Fast index label linking fixture and expected outputs to a specific corruption class.
- Risks:
  - Minimal text can underspecify exact trigger details.
- Study notes: The `metadata_csum` tag is important for scoping; this is not a generic extent corruption case but one tied to checksum-enabled metadata behavior.

