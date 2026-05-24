# Research: sources/base-system/e2fsprogs/tests/f_detect_xfs/expect.nodebugfs

Source group: `group-001650-bc4704eedd9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_detect_xfs/expect`
- **Purpose**: Golden output for the `f_detect_xfs` test when `debugfs` is available.
- **Important behavior captured**:
  - `e2fsck` fails ext superblock checks and prints recovery guidance.
  - Tools (`e2fsck`, `debugfs`, `tune2fs`) identify `test.img` as XFS (`label 'test_filsys'`), proving cross-FS detection messaging.
  - `mke2fs -n` dry-run output confirms ext metadata planning on the same image path.
- **Integration role**: Used by `cmp` in the test script as the pass/fail oracle.
- **Risks**:
  - Very output-string sensitive; upstream wording, localization, or warning-order changes can break test.
  - Relies on stable stderr/stdout formatting across tool versions.

### `sources/base-system/e2fsprogs/tests/f_detect_xfs/expect.nodebugfs`
- **Purpose**: Alternate golden output for environments where `debugfs` is not executable.
- **Important behavior captured**:
  - Keeps `*** debugfs` marker but no debugfs runtime output.
  - Includes an extra `mke2fs` warning about 128-byte inodes and 2038 limits.
- **Integration role**: Selected by script via `if [ -x $DEBUGFS_EXE ]`.
- **Risks**:
  - Divergence from `expect` can mask genuine regressions if only one path is exercised in CI.
  - The 128-byte inode warning is version/config dependent and can be brittle.

### `sources/base-system/e2fsprogs/tests/f_detect_xfs/image.bz2`
- **Purpose**: Compressed fixture image used as test input (`test.img` after decompression).
- **Important symbols/configuration**: Referenced by `IMAGE=$test_dir/image.bz2`; decompressed to `$TMPFILE`.
- **Dependencies**: `bzip2 -d` in the test script.
- **Integration role**: Supplies a known XFS filesystem with label `test_filsys` to trigger “not ext*” code paths.
- **Risks**:
  - Binary fixture is opaque in review; corruption is hard to inspect without decompress/mount tools.
  - Reproducibility depends on fixture integrity and consistent decompression tools.

### `sources/base-system/e2fsprogs/tests/f_detect_xfs/name`
- **Purpose**: Human-readable test description (`detect xfs filesystem`).
- **Integration role**: Typically consumed by harness for reporting (`$test_description` in script output).
- **Risks**: Low; mostly metadata, but mismatches with actual behavior can mislead test triage.

### `sources/base-system/e2fsprogs/tests/f_detect_xfs/script`
- **Purpose**: End-to-end regression test validating that ext-family utilities properly reject/detect XFS input.
- **Important symbols/configuration**:
  - `FSCK_OPT=-fn` (no-write fsck check path).
  - `IMAGE`, `TMPFILE`, `OUT`, `EXP`, `test_name`.
  - Conditional expected file: `expect` vs `expect.nodebugfs` based on `$DEBUGFS_EXE`.
- **Dependencies**:
  - External tools: `bzip2`, `sed`, `cmp`, `diff`, shell utilities.
  - e2fsprogs binaries via env vars: `$FSCK`, `$DEBUGFS`, `$TUNE2FS`, `$MKE2FS`.
  - Harness-provided paths/vars: `$test_dir`, `$cmd_dir/filter.sed`, `$TMPFILE`, `$test_name`, `$test_description`.
- **Integration role**:
  - Produces normalized log (`filter.sed`), compares to expected output, emits `.ok` or `.failed`.
  - Exercises multiple binaries against the same non-ext fixture to catch inconsistent detection behavior.
- **Risks**:
  - Output-based oracle is fragile to message text churn.
  - Missing/incorrect harness env vars causes false failures.
  - `bzip2 -d < $IMAGE > $TMPFILE` overwrites temp image each run; temp-file handling quality depends on harness.
- **Study notes**:
  - Key test intent is not “repair” but **safe refusal + accurate FS identification**.
  - The dual expected files are an explicit portability mechanism for optional `debugfs` availability.

