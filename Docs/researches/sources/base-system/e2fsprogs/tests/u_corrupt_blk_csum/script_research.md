# Research: sources/base-system/e2fsprogs/tests/u_corrupt_blk_csum/script

Source group: `group-001965-4894727938bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/u_corrupt_blk_csum/script`

**Purpose**
- Negative test for `e2undo`: verifies behavior when undo-file block data is intentionally corrupted.
- Confirms `e2undo` fails safely and does **not** modify the filesystem image when corruption is present.

**Important symbols / configuration**
- `test_description`: `"corrupt e2undo block data"`.
- Gate: runs only if `test -x $E2UNDO_EXE`.
- `E2FSPROGS_UNDO_DIR`: undo-file output directory (`$TMPDIR` fallback `/tmp`), exported for tools.
- `TDB_FILE`: expected undo file path: `tune2fs-$(basename $TMPFILE).e2undo`.
- `OUT`: log file (`$test_name.log`).
- Tool variables used: `$MKE2FS`, `$TUNE2FS`, `$E2UNDO`, `$CRCSUM`.
- Filesystem/image params:
  - `dd` creates 512 KiB zeroed file.
  - `mke2fs` uses `-b 1024`, inode size `-I 128`.
  - `tune2fs -I 256` mutates inode size and should generate undo data.
- Corruption step:
  - Computes undo file size in 1 KiB blocks via `stat -c '%s'` (GNU) or `stat -f '%z'` (BSD fallback).
  - Zeros one undo block at `seek=$((undo_blks - 2))` with `conv=notrunc`.

**Dependencies**
- Core utilities: `dd`, `rm`, `stat`, `basename`, `ln`, `touch`, shell arithmetic.
- e2fsprogs binaries via env vars: `mke2fs`, `tune2fs`, `e2undo`.
- Checksum helper: `$CRCSUM`.
- Test harness variables: `$TMPFILE`, `$test_name`, possibly `$E2UNDO_EXE`.

**Integration role**
- Belongs to e2fsprogs test suite under `tests/u_corrupt_blk_csum`.
- Produces pass/fail artifacts expected by harness:
  - success: `$test_name.ok`
  - failure: symlink/log `$test_name.failed` -> `$test_name.log`
- Encodes expected failure semantics:
  - `e2undo` returns non-zero (`res != 0`)
  - post-undo checksum unchanged from pre-undo state (`crc2 == crc1`)
  - image remains different from original pre-`tune2fs` state (`crc2 != crc0`)

**Risks / edge cases**
- Assumes undo file has at least 2 KiB worth of blocks; very small undo files could make `undo_blks - 2` problematic.
- Relies on checksum equality/inequality only; does not inspect filesystem structural validity.
- Silent redirections may hide setup failures except via final condition/log.

**Study notes**
- This test validates “fail closed” integrity handling: corruption should prevent rollback, not cause partial apply.
- Cross-platform `stat` fallback indicates portability intent across GNU/BSD userlands.
- The checksum triplet (`crc0`, `crc1`, `crc2`) is the core oracle for behavior correctness.

