# Research: sources/base-system/e2fsprogs/tests/u_mke2fs/script

Source group: `group-001977-74c3cce0186c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_mke2fs/script`

### Purpose
Regression test for `e2undo` interoperability with `mke2fs`.  
It verifies that after reformatting an image and applying the generated undo log, the image bytes return exactly to the pre-format state (via checksum comparison).

### Important symbols / configuration
- `test_description`: human-readable test label.
- `if test -x $E2UNDO_EXE; then ... fi`: skips test unless `e2undo` binary is executable.
- `E2FSPROGS_UNDO_DIR=${TMPDIR:-/tmp}` + `export`: tells e2fsprogs tools where to place undo files.
- `TDB_FILE=$E2FSPROGS_UNDO_DIR/mke2fs-$(basename $TMPFILE).e2undo`: expected undo log path naming convention.
- `OUT=$test_name.log`: per-test log file.
- `dd ... count=512 bs=1k`: creates a 512 KiB zeroed image at `$TMPFILE`.
- First `$MKE2FS ... -I 128 -b 1024`: establishes initial filesystem state.
- `crc=\`$CRCSUM $TMPFILE\``: baseline checksum.
- Second `$MKE2FS ... -I 256 -O uninit_bg -E lazy_itable_init=1 -b 1024`: mutates filesystem with different inode size/features.
- `$E2UNDO $TDB_FILE $TMPFILE`: applies undo data.
- Final checksum equality (`if [ $crc = $new_crc ]`): pass/fail condition.

### Dependencies
- External tools/binaries from test harness:
  - `$MKE2FS`, `$E2UNDO`, `$CRCSUM`, `dd`, shell utilities (`rm`, `ln`, `touch`, `basename`).
- Harness-provided vars:
  - `$TMPFILE`, `$test_name`, `$E2UNDO_EXE`.
- Filesystem write access to `$TMPDIR` or `/tmp`.

### Integration role
Part of `u_mke2fs` tests in e2fsprogs; validates undo-log generation/consumption path across:
1. `mke2fs` write operation,
2. undo file emission in `E2FSPROGS_UNDO_DIR`,
3. `e2undo` restoration correctness.

This is an end-to-end behavioral check rather than unit-level logic.

### Risks / fragility
- Assumes exact undo filename pattern (`mke2fs-<basename>.e2undo`); naming changes would break test.
- No explicit assertion that undo file exists before `e2undo` call.
- Uses backticks and unquoted vars in comparisons/paths; whitespace in paths could cause issues.
- `lazy_itable_init=1` may introduce timing/environment sensitivity in some contexts (though checksum check after undo mitigates outcome concerns).

### Study notes
- Key behavior under test is byte-identical rollback, not just mountability.
- The two `mke2fs` invocations intentionally differ (`-I 128` vs `-I 256`, plus `uninit_bg`) to ensure meaningful on-disk changes before undo.
- Good file to inspect alongside broader test harness setup for variable initialization and skip semantics.

