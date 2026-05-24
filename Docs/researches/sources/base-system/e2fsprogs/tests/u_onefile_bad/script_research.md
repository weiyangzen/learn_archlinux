# Research: sources/base-system/e2fsprogs/tests/u_onefile_bad/script

Source group: `group-001983-8e6289022637`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_onefile_bad/script`

**Purpose**
- Regression test for undo-log safety: verifies tools do **not** successfully append/use a deliberately corrupted undo file (`.e2undo`) for later operations.
- Confirms filesystem state transitions and rollback behavior across `mke2fs`, `resize2fs`, `tune2fs`, `e2fsck`, and `e2undo`.

**Important symbols and configuration**
- `test_description`: `"check that we cant append a bad undo file"`.
- Gating: runs only if `$RESIZE2FS_EXE` and `$E2UNDO_EXE` are executable.
- Core paths:
- `TDB_FILE=${TMPDIR:-/tmp}/resize2fs-$(basename $TMPFILE).e2undo`
- `OUT=$test_name.log`
- Scratch config: `CONF=$TMPFILE.conf`
- Filesystem profile (`ext4h`) in generated config:
- Enables many ext4 features and hugefile generation.
- Uses `blocksize=4096`, `inode_size=256`.
- `mke2fs` invoked with `-O ^metadata_csum,^64bit` and undo file `$TDB_FILE.0`.
- Integrity checks:
- CRC checkpoints: `crc0`, `crc1`, `crc2`, `crc3`, `crc4`, `crc1_2`, `crc0_2`.
- Feature assertions via `dumpe2fs -h | grep 'Filesystem features:'`.
- Consistent `fsck -f -n` validation after each stage.
- Corruption step:
- `dd if=/dev/zero of=$TDB_FILE.1 bs=4096 count=1 skip=1` corrupts undo file body.

**Dependencies**
- External tools/vars from test harness: `dd`, `cat`, `grep`, shell utilities.
- e2fsprogs commands via env vars: `$MKE2FS`, `$RESIZE2FS`, `$TUNE2FS`, `$FSCK`, `$DUMPE2FS`, `$E2UNDO`, `$CRCSUM`.
- Harness-provided temp/test vars: `$TMPFILE`, `$test_name`, `$TMPDIR`.

**Integration role**
- Belongs to e2fsprogs test suite (`u_onefile_bad`) as a negative/robustness scenario.
- Validates that corrupted undo logs prevent unsafe append-driven changes and preserve expected on-disk feature state.
- Produces harness-compatible pass/fail artifacts: `$test_name.ok` or `$test_name.failed` symlink.

**Risks / fragility**
- Heavy dependence on exact feature-string parsing (`grep 64bit`, `grep metadata_csum`) and command output format.
- Uses command success plus CRC equality/inequality matrix; subtle behavior changes in tools may flip expected CRC relations.
- Potentially confusing final assertion: expects `crc0_2 = crc2` (not `crc0`) after “roll back mke2fs”; this is intentional per script but non-obvious and merits careful interpretation.
- Skip logic is implicit: test silently does nothing if binaries are unavailable.

**Study notes**
- The key expected semantic is “bad undo file must not cause additional mutations”: `crc2 = crc3 = crc4`.
- `resize2fs -b` is used to introduce `64bit` without `metadata_csum`; later attempts to add `metadata_csum` with corrupted undo should not stick.
- Dual undo files separate stages: `.0` for initial `mke2fs`, `.1` shared by later tools to test append/corruption behavior.

