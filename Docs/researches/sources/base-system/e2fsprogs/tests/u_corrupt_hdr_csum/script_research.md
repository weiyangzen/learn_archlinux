# Research: sources/base-system/e2fsprogs/tests/u_corrupt_hdr_csum/script

Source group: `group-001967-33eddffc4eaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_corrupt_hdr_csum/script`

### Purpose
Validates that `e2undo` rejects an undo file with a corrupted header/checksum region.  
The test is considered **pass** only when `e2undo` exits non-zero after corruption is injected.

### Important Symbols / Configuration
- `test_description`: `"corrupt e2undo header"`.
- `if test -x $E2UNDO_EXE; then ... fi`: test runs only if `e2undo` binary is executable.
- `E2FSPROGS_UNDO_DIR=${TMPDIR:-/tmp}`: directs undo file output location.
- `TDB_FILE=...tune2fs-$(basename $TMPFILE).e2undo`: expected undo file path from `tune2fs`.
- `OUT=$test_name.log`: test log sink.
- Tool vars from harness/environment:
  - `$MKE2FS`, `$TUNE2FS`, `$E2UNDO`, `$CRCSUM`, `$TMPFILE`, `$test_name`.

### Behavior Flow
1. Remove stale undo file.
2. Create a 512 KiB zeroed image (`dd`).
3. Build ext filesystem (`mke2fs`, 1K block size, inode size initially 128).
4. Record pre-change checksum (`crc0`).
5. Run `tune2fs -I 256` to force metadata change and emit undo data.
6. Record post-`tune2fs` checksum (`crc1`).
7. Corrupt undo file content with:
   - `dd ... bs=256 count=1 seek=1 conv=notrunc` (zeros one 256-byte block at offset block 1).
8. Run `e2undo $TDB_FILE $TMPFILE`, capture exit status.
9. Record checksum after attempted undo (`crc2`).
10. Pass if exit status is non-zero; fail otherwise. Cleanup temp files.

### Dependencies
- Runtime binaries/utilities: `dd`, `mke2fs`, `tune2fs`, `e2undo`, checksum helper (`$CRCSUM`), shell coreutils.
- Test harness conventions: predefined vars (`$TMPFILE`, `$test_name`, tool paths), `.ok` / `.failed` marker pattern.

### Integration Role
Part of e2fsprogs negative-path undo testing: ensures corrupted undo metadata is detected and not silently applied. It guards robustness/error handling in undo recovery path.

### Risks / Gaps
- Only asserts `e2undo` failure code; does **not** assert filesystem content invariance (`crc2 == crc1`) even though checksums are logged.
- Corruption is fixed to one location/size; may miss other header-corruption patterns.
- Depends on expected undo filename layout from `tune2fs`; naming changes could break the test.
- If prerequisites are missing (`$E2UNDO_EXE` not executable), test silently skips.

### Study Notes
- This is a classic fault-injection test: create valid state, mutate undo artifact, expect controlled failure.
- Logged CRCs are useful for manual debugging even without formal assertions.
- `.ok` / `.failed` markers suggest batch runner discovery based on file presence rather than only exit code.

