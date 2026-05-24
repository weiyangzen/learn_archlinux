# Research: sources/base-system/e2fsprogs/tests/j_corrupt_sb_magic/image.gz

Source group: `group-001841-24a8e4f12c44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/j_corrupt_sb_magic/expect`
- **Purpose**: Golden output for a regression test where `e2fsck` repairs a filesystem with a corrupted superblock/journal state.
- **Important signals**:
  - Detects invalid journal in inode 8, clears stale journal metadata, fixes bitmap/free-block counters.
  - First `fsck` run ends with **exit 1** and “FILE SYSTEM WAS MODIFIED” (expected for repair).
  - Second `fsck` run ends with **exit 0** (clean after repair).
  - `debugfs: cat /a` prints long `a...` payload, verifying user file data remains readable after journal recreation.
- **Dependencies/integration**: Compared by `cmp` in the test script against produced log after filtering.
- **Risks**:
  - Highly brittle to wording/order changes in `e2fsck` messages.
  - Locale/output-format differences can cause false failures if filtering is insufficient.
- **Study notes**: This file captures both correctness of repair actions and idempotence of a second check.

### `sources/base-system/e2fsprogs/tests/j_corrupt_sb_magic/image.gz`
- **Purpose**: Compressed filesystem fixture that reproduces the corruption scenario under test (“corrupt sb magic (csum v3)”).
- **Important signals**: Binary gzip payload, not human-readable in source form; consumed by script via `gzip -d`.
- **Dependencies/integration**: Decompressed to `$TMPFILE`, then checked/repaired twice by `$FSCK`, and inspected by `debugfs`.
- **Risks**:
  - Fixture drift or accidental regeneration can invalidate expected log semantics.
  - Binary artifacts are opaque in review; provenance matters.
- **Study notes**: To inspect internals, decompress and use `dumpe2fs`/`debugfs` rather than reading raw blob text.

### `sources/base-system/e2fsprogs/tests/j_corrupt_sb_magic/name`
- **Purpose**: Human-readable test label shown by harness.
- **Important signals**: `corrupt sb magic (csum v3)` indicates superblock corruption case tied to checksum-v3 metadata path.
- **Dependencies/integration**: Used in test reporting (`$test_description`).
- **Risks**: Minimal functional risk; naming ambiguity can still hurt triage if multiple similar journal/sb tests exist.
- **Study notes**: Useful anchor for mapping failures in CI logs to this specific corruption class.

### `sources/base-system/e2fsprogs/tests/j_corrupt_sb_magic/script`
- **Purpose**: End-to-end test driver: decompress fixture, run `e2fsck` twice, verify file content via `debugfs`, normalize output, compare to expected.
- **Important symbols/config**:
  - Inputs/env: `$DEBUGFS_EXE`, `$FSCK`, `$DEBUGFS`, `$test_dir`, `$TMPFILE`, `$cmd_dir`, `$DIFF_OPTS`, `$test_name`, `$test_description`.
  - `IMAGE=$test_dir/image.gz`, `OUT=$test_name.log`, `EXP` selection between `expect.gz` and `expect`.
  - Two `fsck` invocations with `-fy -N test_filesys`; appends explicit `Exit status is ...`.
  - `sed -f $cmd_dir/filter.sed -e "s;$TMPFILE;test.img;"` stabilizes path-dependent output.
- **Dependencies**: Shell utilities (`test`, `gzip/gunzip`, `sed`, `cmp`, `diff`, `rm`, `touch`) plus e2fsprogs tools.
- **Integration role**: Regression guard in e2fsprogs test suite for journal/superblock recovery behavior and data preservation.
- **Risks**:
  - `gunzip < $test_dir/expect.gz > $EXP1` references `$EXP1` (not set in this snippet), which looks suspicious and may be a bug or harness-provided variable.
  - `FSCK_OPT=-fy` is defined but unused (commands hardcode `-fy`).
  - Strict textual compare can break on benign message changes.
- **Study notes**: Core assertion pattern is “first run repairs, second run clean, file `/a` still readable,” which is a strong integrity + idempotence check.

