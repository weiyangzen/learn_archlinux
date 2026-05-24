# Research: sources/base-system/e2fsprogs/tests/f_bbinode/expect.2

Source group: `group-001626-4172c3f57ee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_bbinode/expect.1`
- **Purpose**: Golden output for the *first* `e2fsck` pass on a deliberately damaged filesystem image where directory entries point to inodes in bad inode-table blocks.
- **Important symbols/configuration**:
  - `Pass 1..5` sequence confirms full `e2fsck` workflow.
  - Repeated prompts `Clear? yes` for entries `a6..a8`, `b1..b5` (inodes `17..24`) show expected interactive repairs.
  - Bitmap/count fixes: `Block bitmap differences: -83`, `Inode bitmap differences: +(41--48)`, free block/inode recount corrections.
  - `FILE SYSTEM WAS MODIFIED` and `Exit status is 1` encode expected “repairs were needed” result.
- **Dependencies**: Tied to `e2fsck` message text/stability and test harness prompt-answer scripting; depends on the paired corrupted image.
- **Integration role**: Baseline for regression testing repair behavior and accounting updates when bad inode-table regions are encountered.
- **Risks**: Fragile to wording/format changes in `e2fsck` output, localization differences, or altered inode/block numbering if test image generation changes.
- **Study notes**: Compare against `expect.2` to understand two-phase tests: initial repair vs clean recheck.

### `sources/base-system/e2fsprogs/tests/f_bbinode/expect.2`
- **Purpose**: Golden output for the *second* `e2fsck` run after fixes from `expect.1`.
- **Important symbols/configuration**:
  - Same `Pass 1..5` structure, but no repair prompts or bitmap/count corrections.
  - Final `Exit status is 0` indicates clean filesystem.
- **Dependencies**: Depends on first run having applied all expected fixes to the same test image/work copy.
- **Integration role**: Verifies idempotence and convergence: after repair, subsequent check must be clean.
- **Risks**: Can fail if first-pass auto-fix behavior changes or if harness reuses image incorrectly (state leakage/reset issues).
- **Study notes**: Use as “postcondition contract” for the corruption scenario in this test case.

### `sources/base-system/e2fsprogs/tests/f_bbinode/image.gz`
- **Purpose**: Compressed test filesystem image containing the crafted corruption scenario (“bad blocks in inode table”).
- **Important symbols/configuration**:
  - Binary gzip payload; not human-readable in this view.
  - Likely unpacked by test harness and fed to `e2fsck` to produce `expect.1`/`expect.2` traces.
- **Dependencies**: Requires gzip decompression and filesystem tooling (`e2fsck`/possibly `debugfs` or image-prep scripts) in test environment.
- **Integration role**: Primary fixture driving deterministic corruption/repair behavior.
- **Risks**: Opaque binary artifact is hard to review; accidental regeneration may silently alter inode/block layout and break expectations.
- **Study notes**: For deeper analysis, decompress and inspect superblock/group/inode tables to map why inodes `17..24` are referenced as bad-block residents.

### `sources/base-system/e2fsprogs/tests/f_bbinode/name`
- **Purpose**: Human-readable test label: `bad blocks in inode table`.
- **Important symbols/configuration**: Single-line descriptor, likely consumed by test listing/reporting scripts.
- **Dependencies**: Depends on harness convention for `name` files in test directories.
- **Integration role**: Improves test discoverability and intent clarity in suite output.
- **Risks**: Low technical risk; mismatch with actual fixture semantics could mislead triage.
- **Study notes**: Confirms interpretation of `expect.1`/`expect.2` and `image.gz` scenario.

