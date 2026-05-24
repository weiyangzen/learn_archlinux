# Research: sources/base-system/e2fsprogs/tests/u_incomplete/script

Source group: `group-001976-e0735988d9c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_incomplete/script`

### Purpose
Regression test for `e2undo` behavior when the undo log is intentionally incomplete.  
It verifies that:
1. `tune2fs` mutates the filesystem and writes an unfinished undo file.
2. `e2undo` can still apply that incomplete undo file.
3. Resulting filesystem is not byte-identical to either endpoint but is recoverable by `fsck` (exit code `1`, meaning fixes were made).

### Important symbols / configuration
- `test_description`: Human-readable test label.
- `E2UNDO_EXE`: Gate; test runs only if `e2undo` executable is available.
- `TDB_FILE`: Undo file path (`/tmp`-scoped, derived from `TMPFILE` basename).
- `TMPFILE`: Backing image file for a small ext4 filesystem (512 KiB file, 1 KiB blocksize).
- `OUT`: Per-test log file (`$test_name.log`).
- `UNDO_IO_SIMULATE_UNFINISHED=1`: Critical fault-injection env var to force unfinished undo output from `tune2fs`.
- `crc0..crc3`: Checksums before tune, after tune, after undo, after fsck.
- Final assertion:
  - `crc0 != crc2`
  - `crc1 != crc2`
  - `crc0 != crc1`
  - `fsck_res == 1`

### Dependencies
External tools/vars expected from harness:
- `$MKE2FS`, `$TUNE2FS`, `$E2UNDO`, `$FSCK`, `$CRCSUM`
- standard utilities: `dd`, `rm`, `basename`, `ln`, `touch`, shell test syntax.
Runtime requires writable temp area and executable test binaries.

### Integration role
This is a targeted fault-path test in e2fsprogs test suite (`u_incomplete` scenario).  
It exercises cross-tool interaction:
- filesystem creation (`mke2fs`)
- metadata feature toggle with undo logging (`tune2fs -z`)
- undo replay (`e2undo`)
- consistency repair (`fsck -y`)
It writes `.ok`/`.failed` sentinel files for harness result collection.

### Risks / fragility
- Tight coupling to `fsck` exit semantics (`1` expected). Different wrapper behavior could fail test.
- Checksum comparison is content-level only; no structural invariant checks beyond `fsck`.
- Uses `/tmp` and derived filenames; collisions are unlikely but possible in poorly isolated environments.
- Test passes when post-undo state is *different* from both pre/post-tune images, which may be non-obvious and could confuse maintainers without context.

### Study notes
- The test is validating graceful degradation, not perfect rollback.
- `UNDO_IO_SIMULATE_UNFINISHED` is the key mechanism to reproduce interrupted undo-log generation.
- Feature change under test is `metadata_csum` enablement on ext4 with initial image created using `^metadata_csum,64bit`.

