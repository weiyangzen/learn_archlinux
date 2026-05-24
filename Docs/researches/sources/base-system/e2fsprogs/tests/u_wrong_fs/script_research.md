# Research: sources/base-system/e2fsprogs/tests/u_wrong_fs/script

Source group: `group-001991-36ed6e41602e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_wrong_fs/script`

### Purpose
Regression-style shell test for `e2undo` behavior when its undo log (`-z` output from `tune2fs`) is replayed onto a *different filesystem instance* (same file path, re-created FS). It verifies `e2undo` does **not** wrongly mutate the new filesystem.

### Important symbols / configuration
- `test_description`: `"e2undo on the wrong fs"`.
- Guard: `if test -x $E2UNDO_EXE; then ... fi` skips test when executable is unavailable.
- Scratch files:
  - `TMPFILE`: backing image file (provided by harness).
  - `TDB_FILE=${TMPDIR:-/tmp}/tune2fs-$(basename $TMPFILE).e2undo`: undo DB path.
  - `OUT=$test_name.log`: log output.
- FS creation command (reused twice):
  - `mke2fs ... -T ext4 -O ^metadata_csum,64bit -E lazy_itable_init=1 -b 1024`
- Mutation under test:
  - `tune2fs -O metadata_csum -z $TDB_FILE $TMPFILE` (enables feature and writes undo log).
- Integrity checks:
  - `crc0/1/2/3` from `$CRCSUM $TMPFILE` before/after each phase.
- Pass condition:
  - `crc3 == crc2` and `crc2 != crc1`.

### Dependencies
- External tools/vars from test harness: `$E2UNDO_EXE`, `$E2UNDO`, `$MKE2FS`, `$TUNE2FS`, `$CRCSUM`, `$TMPFILE`, `$test_name`.
- System tools: `dd`, `rm`, `ln`, `touch`, `basename`, shell test syntax.
- Writable temp directories (`$TMPDIR` or `/tmp`).

### Integration role
Part of e2fsprogs test suite; specifically validates safety semantics of undo replay when filesystem identity changed after undo log capture. This helps prevent destructive cross-application of undo data.

### Risks / edge cases
- CRC-based oracle checks raw image bytes, not semantic FS health; some subtle corruptions might not be distinguished if CRC collisions (very unlikely).
- Re-running `mke2fs` with same options is assumed to create different content from post-`tune2fs` state (`crc2 != crc1` check partly asserts this).
- Test silently skipped if `E2UNDO_EXE` missing; coverage gaps possible in constrained builds.
- Uses fixed 512 KiB image; behavior may differ on larger/more complex layouts.

### Study notes
- Core idea: create FS → mutate with undo log capture → recreate FS in same file → attempt undo replay.
- Success criterion intentionally checks *no change* after replay onto wrong FS (`crc3 == crc2`), proving replay was rejected or ineffective.
- Presence of `.ok` / `.failed` markers suggests harness scans sentinel files for result aggregation.

