# Research: sources/base-system/e2fsprogs/tests/u_resize2fs_opt/script

Source group: `group-001984-868362c158fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_resize2fs_opt/script`

### Purpose
Validates the `resize2fs -z` undo-log path by proving that:
1. resizing changes filesystem image bytes, and  
2. `e2undo` can restore the pre-resize state exactly.

It does this through CRC comparisons of the raw image file before resize, after resize, and after undo.

### Important symbols / configuration
- `test_description`: `"e2undo with resize2fs -z"`.
- Gate condition: runs only if both `$RESIZE2FS_EXE` and `$E2UNDO_EXE` are executable.
- `TDB_FILE`: undo log path in `${TMPDIR:-/tmp}` with a derived name from `$TMPFILE`.
- `OUT`: log file (`$test_name.log`).
- Image setup:
  - `dd ... bs=1k count=512` creates a 512 KiB backing file.
  - `mke2fs` options: ext4, 1 KiB block size, 256 blocks, `^metadata_csum,64bit`, `lazy_itable_init=1`.
- Checksums:
  - `crc0`: before resize.
  - `crc1`: after `resize2fs -z`.
  - `crc2`: after `e2undo`.
- Pass condition:
  - `crc0 == crc2` and `crc1 != crc2`.
  - On success: touch `$test_name.ok`; on failure: link log to `$test_name.failed`.

### Dependencies
- External tools/vars: `dd`, `mke2fs`, `resize2fs`, `e2undo`, checksum tool via `$CRCSUM`.
- Harness-provided variables: `$TMPFILE`, `$test_name`, `$MKE2FS`, `$RESIZE2FS`, `$E2UNDO`, `$RESIZE2FS_EXE`, `$E2UNDO_EXE`.
- Writable temp/log locations.

### Integration role
This is a functional regression test in `e2fsprogs`’ resize/undo area. It verifies cross-tool contract:
- `resize2fs -z` must emit sufficient undo metadata.
- `e2undo` must replay that metadata to return the image to byte-identical state.

### Risks / edge cases
- Reliance on full-file CRC equality can fail if any nondeterministic write occurs (timestamps/metadata behavior), though options aim to reduce variability.
- Quoting is minimal (`$TMPFILE`, `$TDB_FILE`), so unusual paths with spaces could break.
- `rm -f $TDB_FILE $TMPFILE` at end assumes these vars are safe and set.
- If prerequisite executables are missing, test silently skips (no explicit skip marker here).

### Study notes
- The test intentionally disables `metadata_csum` and `64bit`, likely to keep format simple/compatible for this scenario.
- `-E lazy_itable_init=1` means inode table init can be deferred; despite that, checksum logic still expects deterministic revert.
- This script is a good reference for minimal end-to-end validation of “operation + undo restores exact bytes,” not just mountability.

