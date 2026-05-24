# Research: sources/base-system/e2fsprogs/tests/u_mke2fs_opt_offset/script

Source group: `group-001980-6504530433e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_mke2fs_opt_offset/script`

### Purpose
Regression test for `mke2fs -E offset=...` + `e2undo` interoperability.  
It verifies that undo metadata correctly records filesystem offset and that applying undo restores the original image checksum, including tricky offset edge cases that previously broke `undo_write_tdb` logic.

### Important Symbols / Configuration
- `test_description`: human-readable test label.
- `OUT="$test_name.log"`: log sink for all command output.
- `TDB_FILE="$TMPFILE.e2undo"`: undo DB path.
- `E2UNDO_FEATURE_COMPAT_OFFSET=1`: expected compat feature bit for offset support.
- `trap "rm -f $TDB_FILE"`: cleanup on exit/signals.
- `test_e2undo_mke2fs_off OFF`:
  - Builds synthetic backing file (`a` prefix of size `OFF`, then `b` payload, then `c` tail).
  - Captures baseline CRC (`crc_exp`), runs `mke2fs -z ... -E offset="$OFF"`.
  - Runs offset-specific mutation hook `supplement_test_$OFF`.
  - Dumps undo header (`e2undo -h`) for diagnostics.
  - Applies undo and checks:
    - CRC restored (`crc_act`),
    - key count (`nr keys`) equals `3` (tests key-extension path across tdb blocks 30/31),
    - header `fs offset` equals input offset,
    - compat bitmask includes `E2UNDO_FEATURE_COMPAT_OFFSET`.
  - Writes detailed mismatch diagnostics to `"$test_name.failed"`.
- `supplement_test_2048`: intentionally mutates two blocks after FS end to document current overwrite behavior by `e2undo`.
- `supplement_test_96255`: no-op.

### Dependencies
External commands via harness vars:
- `$DD`, `$MKE2FS`, `$E2UNDO`, `$CRCSUM`.
Shell tools:
- `yes`, `grep`, `cut`, arithmetic expansion, test `[ ... ]`.
Implicit harness-provided vars:
- `$test_name`, `$TMPFILE`.

### Integration Role
Part of e2fsprogs test suite validating undo I/O correctness for non-zero offsets, especially historical bug conditions:
- even offset smaller than TDB data size (`2048`),
- odd offset with maximal in-block misalignment (`96255`).

Success/failure signaling follows suite convention:
- writes `"$test_name.failed"` on mismatch,
- emits `...: ok` and touches `"$test_name.ok"` when clean.

### Risks / Fragility
- Exact parsing of `e2undo -h` output (`grep "^nr keys:"`, `"^fs offset:"`, `"^compat:"`) is format-sensitive.
- Hardcoded `num_keys_exp=3` assumes stable key-packing behavior.
- `supplement_test_2048` documents behavior that may be considered a bug; future fix could require expectation updates.
- Relies on dynamic dispatch `supplement_test_$OFF`; adding new offsets requires matching function.

### Study Notes
- Comments preserve concrete historical failure modes (wrong `backing_blk_num`, bad `data_ptr`, wrong read origin/size), useful for tracing regressions to `undo_io.c`.
- Test intentionally covers both alignment classes (even, odd; below/above internal data-size threshold) rather than generic random offsets.

