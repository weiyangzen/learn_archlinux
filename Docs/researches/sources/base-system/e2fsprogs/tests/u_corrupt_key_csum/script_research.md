# Research: sources/base-system/e2fsprogs/tests/u_corrupt_key_csum/script

Source group: `group-001968-5ed8fb78c6f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/u_corrupt_key_csum/script`

**Purpose**
- Validates `e2undo` behavior when undo metadata is intentionally corrupted (specifically the tail block, described as “key data” corruption).
- Confirms fail-safe behavior: corrupted undo data should *not* roll back filesystem changes.

**Important symbols / configuration**
- `E2UNDO_EXE`: gate; test only runs if executable exists.
- `E2FSPROGS_UNDO_DIR`: undo file directory (`$TMPDIR` fallback to `/tmp`), exported for `tune2fs`/undo tooling.
- `TDB_FILE`: expected undo DB path (`tune2fs-<tmpfile>.e2undo`).
- `TMPFILE`: 512 KiB zeroed image used as disposable filesystem target.
- `MKE2FS`, `TUNE2FS`, `E2UNDO`, `CRCSUM`: tool variables from test harness.
- `crc0`, `crc1`, `crc2`: checksums before mutation, after `tune2fs`, and after `e2undo`.

**Behavior flow**
1. Create filesystem image via `mke2fs` (1024 block size, inode size 128).
2. Record `crc0`.
3. Run `tune2fs -I 256` (mutates inode size), record `crc1`.
4. Corrupt last 1 KiB block of undo file (`dd ... seek=undo_blks-1 conv=notrunc`).
5. Run `e2undo`, record `crc2`.
6. Pass condition: `crc0 != crc1` and `crc1 == crc2`.
   - Meaning: mutation happened, and corrupted undo did not revert content.

**Dependencies**
- Core Unix tools: `dd`, `stat`, `basename`, shell arithmetic.
- Dual `stat` syntax (`-c` GNU, `-f` BSD) for portability.
- Test harness variables and conventions (`test_name`, `.ok/.failed` markers, log file).

**Integration role**
- Part of e2fsprogs undo/corruption test coverage.
- Guards against unsafe recovery from damaged undo metadata (integrity over forced rollback).

**Risks / fragility**
- If `TDB_FILE` isn’t created or is too small, `seek=$((undo_blks - 1))` can become invalid.
- No `set -e`; failures can cascade into misleading checksum comparisons.
- Relies on deterministic `CRCSUM` tool behavior and stable image generation flags.

**Study notes**
- The expected result is intentionally “no rollback” (`crc2 == crc1`), not restoration (`crc2 == crc0`).
- Good example of negative-path testing for recovery tooling: verify refusal/safe no-op under corruption.

