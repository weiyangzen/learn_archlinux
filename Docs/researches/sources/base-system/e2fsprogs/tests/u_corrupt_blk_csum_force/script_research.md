# Research: sources/base-system/e2fsprogs/tests/u_corrupt_blk_csum_force/script

Source group: `group-001966-d323809da3f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_corrupt_blk_csum_force/script`

### Purpose
This test exercises `e2undo` behavior when the undo log (`.e2undo`) is intentionally corrupted, specifically to force replay of bad block data and verify resulting filesystem image checksum changes in a nontrivial way.

### Important symbols / configuration
- `test_description`: `"force replay of corrupt e2undo block data"`.
- Guard: runs only if `E2UNDO_EXE` is executable (`test -x $E2UNDO_EXE`).
- `E2FSPROGS_UNDO_DIR`: set to `${TMPDIR:-/tmp}` and exported; controls undo file location.
- `TDB_FILE`: `tune2fs-$(basename $TMPFILE).e2undo` in undo dir.
- `OUT`: `$test_name.log`.
- Tools/vars used: `$MKE2FS`, `$TUNE2FS`, `$E2UNDO`, `$CRCSUM`, `$TMPFILE`, `$test_name`.

### Flow and key operations
1. Create a 512 KiB zeroed file (`dd`) as test image.
2. Format ext filesystem (`mke2fs ... -b 1024 -I 128`), record checksum `crc0`.
3. Run `tune2fs -I 256` (inode size change), record checksum `crc1`.
4. Compute undo file block count from file size (`stat`, Linux/BSD fallback).
5. Corrupt second-to-last 1 KiB block in undo file with zeros (`dd ... seek=$((undo_blks-2)) conv=notrunc`).
6. Run `e2undo -f` to force replay from corrupted undo log, record checksum `crc2`.
7. Pass condition: `crc2` must differ from both `crc1` and `crc0`.
8. Emit `.ok` or `.failed` marker and clean temporary files.

### Dependencies
- External binaries: `dd`, `stat`, `basename`, plus e2fsprogs utilities (`mke2fs`, `tune2fs`, `e2undo`), checksum helper (`$CRCSUM`).
- Shell arithmetic and POSIX/Bourne shell features.
- Filesystem write access in temp directory.

### Integration role
Part of e2fsprogs test coverage for undo/recovery edge cases, specifically corruption-handling pathways and `-f` forced replay semantics. Produces standard per-test log and pass/fail artifacts used by harness conventions.

### Risks / fragility
- Assumes undo file has at least 2 blocks; `undo_blks-2` could underflow for tiny files.
- Relies on checksum tool output format being directly comparable as strings.
- Corruption target is fixed near end of file; effectiveness depends on undo file layout.
- Test expectation is unusual: success requires ending in neither pre- nor post-`tune2fs` checksum, so behavior changes in undo replay internals could alter determinism.

### Study notes
- Useful for understanding how e2fsprogs tests intentionally induce metadata corruption and validate outcomes via whole-image checksums.
- The Linux/BSD dual `stat` pattern is a portability idiom worth reusing in shell tests.
- Marker-file pattern (`.ok` / `.failed`) indicates compatibility with broader e2fsprogs test harness reporting.

