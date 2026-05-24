# Research: sources/base-system/e2fsprogs/tests/u_force/script

Source group: `group-001974-fa9ab44e2754`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_force/script`

**Purpose**
- Regression/behavior test for `e2undo` force mode (`-f`) when the undo log is damaged.
- Verifies normal `e2undo` refuses/does not fully revert with corrupted undo data, while `e2undo -f` still replays enough to change filesystem state as expected.

**Important symbols and configuration**
- `test_description="e2undo force"`: test label.
- Gate: `if test -x $E2UNDO_EXE; then ... fi` runs only if `e2undo` executable is present.
- Key paths:
- `TDB_FILE=${TMPDIR:-/tmp}/tune2fs-$(basename $TMPFILE).e2undo` (undo file)
- `OUT=$test_name.log` (log file)
- Filesystem setup:
- `dd ... count=512` creates 512 KiB backing file.
- `mke2fs ... -T ext4 -O ^metadata_csum,64bit -E lazy_itable_init=1 -b 1024` builds ext4 image with `metadata_csum` initially disabled.
- Mutation under test:
- `tune2fs -O metadata_csum -z $TDB_FILE $TMPFILE` enables feature and writes undo data.
- Integrity probes:
- `crc0/crc1/crc2/crc3` from `$CRCSUM $TMPFILE` before/after operations.
- Corruption injection:
- `dd if=/dev/zero of=$TDB_FILE bs=4 count=1 seek=127 conv=notrunc` overwrites a word in undo file.
- State check:
- `MUST_FSCK` from `dumpe2fs | grep 'Filesystem state:.*not clean' -c`.

**Dependencies**
- External tools/vars: `dd`, `grep`, and e2fsprogs test harness variables (`$MKE2FS`, `$TUNE2FS`, `$E2UNDO`, `$DUMPE2FS`, `$CRCSUM`, `$TMPFILE`, `$test_name`).
- Relies on shell environment and writable temp directory.

**Integration role**
- Part of e2fsprogs test suite (`tests/u_force`), likely targeting undo-log robustness semantics.
- Produces `.ok` or `.failed` marker plus log, matching harness convention for pass/fail collection.

**Pass/fail logic encoded**
- Pass requires all:
- filesystem marked not clean (`MUST_FSCK == 1`)
- forced undo changed image back away from post-`tune2fs` state (`crc1 = crc2` and `crc3 != crc0`, `crc2 != crc0`)
- This distinguishes behavior between `e2undo` and `e2undo -f` on corrupted undo metadata.

**Risks / fragility**
- CRC equality/inequality logic assumes deterministic image content and stable `$CRCSUM` behavior.
- Very small filesystem image (512 KiB) may be sensitive to tool/version differences.
- Corruption offset (`seek=127`, `bs=4`) is hardcoded; format/layout changes in undo files could weaken test intent.
- Uses grep on localized/plaintext dumpe2fs output (`Filesystem state:`), potentially locale-sensitive.

**Study notes**
- This script is a good reference for how e2fsprogs tests simulate partial undo-log corruption.
- Key behavioral contract inferred: `-f` permits replay despite undo file damage, potentially leaving FS requiring fsck.

