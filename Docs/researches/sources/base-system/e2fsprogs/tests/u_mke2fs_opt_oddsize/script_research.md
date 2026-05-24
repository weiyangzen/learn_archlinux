# Research: sources/base-system/e2fsprogs/tests/u_mke2fs_opt_oddsize/script

Source group: `group-001979-9db5e9d6d07c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/u_mke2fs_opt_oddsize/script`

### Purpose
Regression-style test that validates `e2undo` can correctly revert changes made by `mke2fs -z` when the backing file/device size is not 32k-aligned.

### Important symbols and configuration
- `test_description`: human-readable scenario.
- Guard: `if test -x $E2UNDO_EXE; then` skips test unless `e2undo` binary is executable.
- `TDB_FILE`: undo log path (`$TMPDIR` fallback to `/tmp`), named from `TMPFILE`.
- `OUT=$test_name.log`: captures command output.
- Test image construction:
  - `dd if=/dev/zero ... count=512` creates 512 KiB base file.
  - `yes "abc123abc123abc" | dd ... count=8 >> $TMPFILE` appends 8 KiB patterned data to force odd/non-aligned total size.
- Integrity checks:
  - `crc0` before `mke2fs`
  - `crc1` after `mke2fs`
  - `crc2` after `e2undo`
- `mke2fs` invocation:
  - `-q -F -o Linux -T ext4 -E lazy_itable_init=1 -b 1024 -z $TDB_FILE`
  - Key flag under test is `-z` (write undo data).
- Pass condition:
  - `[ $crc0 = $crc2 ] && [ $crc1 != $crc2 ]`
  - i.e., undo restores original bytes, and filesystem creation actually changed image.

### Dependencies
- External tools/binaries: `dd`, `yes`, `mke2fs`, `e2undo`, checksum tool via `$CRCSUM`, shell utilities (`rm`, `ln`, `touch`, `basename`).
- Harness-provided env vars: `E2UNDO_EXE`, `TMPFILE`, `TMPDIR`, `MKE2FS`, `E2UNDO`, `CRCSUM`, `test_name`.

### Integration role
- Fits e2fsprogs test harness conventions (`$test_name.log`, `.ok`, `.failed` symlink).
- Focuses on interaction between `mke2fs` undo logging and `e2undo` replay, specifically edge sizing behavior.

### Risks / fragility
- Silent skip when `E2UNDO_EXE` missing can hide coverage gaps.
- CRC comparison assumes deterministic `$CRCSUM` output and no file mutation by other processes.
- Uses temp paths/files; collisions or permission issues in shared `/tmp` could affect reliability.
- Cleanup only runs inside guard; if guard fails, preexisting temp artifacts from earlier runs may persist.

### Study notes
- Good example of black-box recovery verification via pre/post checksums rather than parsing filesystem metadata.
- Odd-size construction is intentional and central; preserve this when refactoring.
- Failure artifact strategy (`.failed` symlink to log) is useful for large batch test diagnostics.

