# Research: sources/base-system/e2fsprogs/tests/u_mke2fs_opt/script

Source group: `group-001978-839d0f4aeb7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_mke2fs_opt/script`

### Purpose
Regression-style test for **`mke2fs -z` undo logging** with `e2undo`.  
It verifies that:
1. Running `mke2fs` with `-z <undo-file>` changes the image, and  
2. Applying `e2undo` restores the image bytes to the pre-`-z` state (CRC match).

### Important symbols / configuration
- `test_description="e2undo with mke2fs -z"`
- Guard: `if test -x $E2UNDO_EXE; then ... fi` (skip if `e2undo` executable unavailable).
- `TDB_FILE=${TMPDIR:-/tmp}/mke2fs-$(basename $TMPFILE).e2undo`: undo log path.
- `OUT=$test_name.log`: per-test log.
- Image setup: `dd if=/dev/zero of=$TMPFILE bs=1k count=512` (512 KiB test image).
- First format (baseline state to later restore to):  
  `mke2fs -F -o Linux -I 128 -b 1024 $TMPFILE`
- Second format under test (with undo):  
  `mke2fs -q -F -o Linux -T ext4 -E lazy_itable_init=1 -b 1024 -z $TDB_FILE $TMPFILE`
- CRC checkpoints:
  - `crc0`: after baseline format
  - `crc1`: after `-z` format
  - `crc2`: after `e2undo`
- Pass condition: `[ $crc0 = $crc2 ] && [ $crc1 != $crc2 ]`
- Result markers: `touch $test_name.ok` or symlink `$test_name.failed -> $test_name.log`.

### Dependencies
- External tools/binaries expected from test harness:
  - `$MKE2FS`, `$E2UNDO`, `$E2UNDO_EXE`, `$CRCSUM`
  - standard utils: `dd`, `rm`, `basename`, `touch`, `ln`, shell test operators.
- Harness-provided vars: `$TMPFILE`, `$test_name`, possibly `$TMPDIR`.

### Integration role
Part of e2fsprogs test suite (`u_mke2fs_opt` area), focused on option-level behavior of `mke2fs`.  
It validates interoperability between `mke2fs` undo logging (`-z`) and `e2undo` recovery workflow.

### Risks / edge cases
- Silent skip when `E2UNDO_EXE` is not executable; can mask missing coverage in some environments.
- Assumes deterministic checksum-relevant state for this workflow; changes in mkfs defaults may affect expected CRC transitions.
- Uses fixed small image size and 1 KiB blocks; coverage may not reflect larger/other block-size scenarios.
- Cleanup runs only inside guard block; if guard fails, no temp artifacts from this script are created, but external harness behavior is assumed.

### Study notes
- This is a **byte-level integrity** test, not semantic fs check (`e2fsck`) validation.
- The two-step mkfs sequence is intentional: it creates a known pre-`-z` baseline (`crc0`) to test true rollback.
- Logging is sufficient to diagnose failures (`$test_name.log` captures commands and CRC values).

