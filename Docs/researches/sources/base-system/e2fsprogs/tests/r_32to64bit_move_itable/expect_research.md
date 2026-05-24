# Research: sources/base-system/e2fsprogs/tests/r_32to64bit_move_itable/expect

Source group: `group-001906-d03dcdb63b28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/r_32to64bit_move_itable/expect`
- **Purpose**: Golden output for the regression test that converts an ext4 image from 32-bit metadata layout to 64-bit (`resize2fs -b`) when inode tables may need relocation.
- **Important observed metadata changes**:
  - `Filesystem features` gains `64bit`.
  - `Group descriptor size` appears as `64` after conversion.
  - `Free blocks` changes (`764 -> 734`), reflecting extra metadata overhead from larger group descriptors / layout shifts.
  - Group descriptor table ranges (`gdt`) expand in backup-superblock groups (for example `2-4` becomes `2-7` in group 0), and bitmap/itable block numbers shift accordingly.
- **Dependencies implied**: Output format of `mke2fs`, `resize2fs`, `e2fsck`, `dumpe2fs`, and test harness filtering (`filter.sed`) must stay stable enough for textual comparison.
- **Integration role**: Used by `cmp` in the test script as the pass/fail oracle after normalizing transient fields.
- **Risks**:
  - Fragile to harmless formatting/version drift in tool output.
  - Numeric fields like free blocks can change with allocator or metadata policy tweaks, causing false failures.
- **Study notes**:
  - This file documents expected structural side effects of enabling `64bit` on a small-block ext4 image.
  - The large `group:block:...` diff is the key evidence that metadata relocation happened, not just feature-bit toggling.

## `sources/base-system/e2fsprogs/tests/r_32to64bit_move_itable/name`
- **Purpose**: Human-readable test label: `convert 32 to 64bit w/ itable move`.
- **Important symbols/configuration**: Encodes scenario intent in short form; used by harness reporting (`ok`/`failed` lines).
- **Dependencies**: Consumed by higher-level test runner variables (`test_name`, `test_description` flow).
- **Integration role**: Improves test result readability and disambiguates this case from other resize/feature-conversion tests.
- **Risks**:
  - Minimal technical risk; mostly naming clarity risk if scenario changes but label is not updated.
- **Study notes**:
  - Confirms this is specifically about conversion with inode-table movement, not generic 32->64 feature conversion.

## `sources/base-system/e2fsprogs/tests/r_32to64bit_move_itable/script`
- **Purpose**: End-to-end regression script that builds a crafted ext4 filesystem, converts it to 64-bit, validates integrity, and compares metadata diff against `expect`.
- **Important symbols/configuration**:
  - Tool gates: `RESIZE2FS_EXE`, `DEBUGFS_EXE`; skips test if missing.
  - `FSCK_OPT=-fn`: read-only consistency checks.
  - Custom `mke2fs` config (`ext4h`) with 1K block size, 256-byte inodes, huge-file generation, and selected feature flags:
    - Includes: `has_journal, extent, huge_file, uninit_bg, dir_nlink, extra_isize, sparse_super, filetype, ext_attr`
    - Excludes: `dir_index, resize_inode, meta_bg, flex_bg`
  - Conversion command: `$RESIZE2FS -b -f $TMPFILE`.
  - Metadata capture: `dumpe2fs -h` and `-g`, filtered via `filter.sed`, then `diff -u`.
  - Verification: normalize output (`sed` path and noise filtering), `cmp` against `expect`, produce `.ok` or `.failed`.
- **Dependencies**:
  - Runtime binaries: `mke2fs`, `resize2fs`, `dumpe2fs`, `e2fsck` (`$FSCK`), `sed`, `diff`, `cmp`, shell utilities.
  - Harness-provided vars: `test_name`, `test_description`, `test_dir`, `cmd_dir`, `TMPFILE`, `DIFF_OPTS`.
- **Integration role**:
  - Part of e2fsprogs regression suite validating a specific metadata migration behavior.
  - Guards against regressions where `-b` conversion succeeds superficially but fails to preserve consistent ext4 layout.
- **Risks**:
  - Highly output-sensitive; upstream message formatting changes can break test without functional regression.
  - Reliance on fixed-size/feature recipe may miss edge cases from other block sizes or feature combinations.
  - `tail -n +3` assumes unified diff header shape; brittle if diff tooling behavior changes.
- **Study notes**:
  - The test checks both semantic success (`e2fsck` exits 0 before/after) and structural expectation (specific metadata delta).
  - Disabling features like `meta_bg` and `flex_bg` appears intentional to force a layout where descriptor growth triggers observable table movement.

