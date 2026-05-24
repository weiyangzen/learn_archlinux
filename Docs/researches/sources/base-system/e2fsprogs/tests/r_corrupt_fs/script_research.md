# Research: sources/base-system/e2fsprogs/tests/r_corrupt_fs/script

Source group: `group-001911-5c6ef461778e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/r_corrupt_fs/expect`
- **Purpose**: Golden output for a regression test that checks `resize2fs -P` behavior on a deliberately corrupted ext4 filesystem.
- **Important content**:
  - Expected command transcript includes:
    - `mke2fs ... -b 1024 ... 32M`
    - `debugfs ... set_bg 1 free_blocks_count 65536`
    - `resize2fs -P`
  - Expected result line: `Estimated minimum size of the filesystem: 6604`.
- **Integration role**: Compared against filtered runtime output via `cmp` in the test script; this file is the pass/fail oracle.
- **Risks**:
  - Output sensitivity to tool/version changes (especially wording/format of `resize2fs -P`).
  - Hardcoded numeric expectation (`6604`) may drift if allocator/check logic changes.
- **Study notes**:
  - This test validates resilience/predictability under metadata corruption, not normal filesystem sizing.

## `sources/base-system/e2fsprogs/tests/r_corrupt_fs/name`
- **Purpose**: Human-readable test description used by harness output.
- **Important content**: `"resize2fs -P of a corrupted file system"`.
- **Integration role**: Likely mapped to `$test_description` and shown in `ok/failed/skipped` status lines.
- **Risks**:
  - Minimal; mostly reporting metadata.
- **Study notes**:
  - Confirms intent: focused specifically on `-P` minimum-size estimation under corruption.

## `sources/base-system/e2fsprogs/tests/r_corrupt_fs/script`
- **Purpose**: End-to-end test driver that creates an ext4 image, corrupts a block-group field, runs `resize2fs -P`, normalizes output, and compares with expected output.
- **Important symbols/configuration**:
  - Executable checks: `$RESIZE2FS_EXE`, `$DEBUGFS_EXE`.
  - Tool vars: `$MKE2FS`, `$DEBUGFS`, `$RESIZE2FS`.
  - Temp/output vars: `$TMPFILE`, `$OUT`, `$EXP`, `$TIMEOUT`.
  - Corruption operation: `debugfs -w -R "set_bg 1 free_blocks_count 65536"`.
  - Timeout capability probe: `timeout -v 1s true`; if available, runs `resize2fs` with `timeout -v 30s`.
  - Output normalization: `sed -f $cmd_dir/filter.sed`.
- **Dependencies**:
  - External binaries: `mke2fs`, `debugfs`, `resize2fs`, `timeout` (optional), `gunzip`, `sed`, `cmp`, `diff`.
  - Harness-provided env vars (`$test_name`, `$test_dir`, `$cmd_dir`, `$DIFF_OPTS`, etc.).
- **Integration role**:
  - Standard e2fsprogs test pattern: generate `$OUT`, compare to `$EXP`, emit `.ok` or `.failed` artifact for harness consumption.
- **Risks / notable issues**:
  - `gunzip < $test_dir/expect.gz > $EXP1` writes to `$EXP1`, but `EXP` is set to `$test_name.tmp`; this looks inconsistent and may be a bug/path mismatch if `expect.gz` exists.
  - Echoed command uses `/tmp/foo.img` while execution uses `$TMPFILE`; relies on `filter.sed` to normalize paths.
  - Corruption value `65536` against `free_blocks_count` is intentionally out-of-range for test semantics; future validation hardening in tools may alter output/exit behavior.
- **Study notes**:
  - Good example of corruption-focused regression testing with output filtering to reduce environment noise.
  - Timeout wrapper indicates historical concern about hangs/crashes when parsing damaged metadata.

