# Research: sources/base-system/e2fsprogs/tests/u_e2fsck_opt/script

Source group: `group-001972-71d032e91053`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/u_e2fsck_opt/script`

**Purpose**
- Regression test for `e2fsck -z` undo logging: verifies that running `e2undo` restores the filesystem image byte-for-byte to its pre-`e2fsck` state.

**Important symbols / configuration**
- `test_description="e2undo with e2fsck -z"`: test intent label.
- Guard: `if test -x $E2UNDO_EXE; then ... fi` skips test when `e2undo` binary is unavailable.
- `TDB_FILE=${TMPDIR:-/tmp}/e2fsck-$(basename $TMPFILE).e2undo`: undo log path.
- `OUT=$test_name.log`: captures command transcript/output.
- Image setup:
  - `dd ... count=512` creates 512 KiB test image.
  - `mke2fs ... -T ext4 -O ^metadata_csum,64bit -E lazy_itable_init=1 -b 1024` creates ext4 with specific feature toggles.
- Checksums:
  - `crc0` before fsck, `crc1` after fsck, `crc2` after undo via `$CRCSUM`.
- Pass condition:
  - `[ $crc0 = $crc2 ] && [ $crc1 != $crc2 ]` (undo must restore original, and fsck must have changed image).

**Dependencies**
- External tools/vars from harness: `$E2UNDO_EXE`, `$E2UNDO`, `$MKE2FS`, `$FSCK`, `$CRCSUM`, `$TMPFILE`, `$test_name`.
- Standard shell utilities: `dd`, `rm`, `basename`, `ln`, `touch`, `echo`.

**Integration role**
- Lives in `u_e2fsck_opt` test set; validates interaction between `e2fsck` undo-file generation (`-z`) and `e2undo` replay.
- Produces `.ok`/`.failed` markers and logs in expected harness style for automated test pipelines.

**Risks / fragility**
- Assumes `e2fsck -f -y` performs at least one write; if no write occurs, `crc1 == crc0` and test fails even if undo path is fine.
- Hardcoded filesystem options may hide behavior differences on newer feature sets.
- Uses `/tmp` fallback; path collisions are mitigated by `basename $TMPFILE` but still relies on harness uniqueness.

**Study notes**
- `lazy_itable_init=1` likely chosen to force post-format metadata changes during fsck, satisfying `crc1 != crc2`.
- Follow-up context should be read from neighboring tests in `tests/u_e2fsck_opt/` and harness definitions for `CRCSUM`/`TMPFILE` semantics.

