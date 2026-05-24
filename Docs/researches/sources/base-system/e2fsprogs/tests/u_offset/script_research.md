# Research: sources/base-system/e2fsprogs/tests/u_offset/script

Source group: `group-001982-c7d2bf29ab38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_offset/script`

### Purpose
Validates `e2undo` behavior around filesystem offsets (`-o`) and undo-file header compatibility metadata. It checks both data restoration correctness (via CRC) and header fields (`fs offset`, `compat`) across multiple offset scenarios.

### Important Symbols / Configuration
- `test_description`: test intent string.
- `OUT`, `TMPFILE2`, `TDB_FILE`: log and temp artifacts.
- `E2UNDO_FEATURE_COMPAT_OFFSET=1`: bitmask for offset feature in undo header.
- `trap "rm -f ..."`: cleanup on exit/signals.
- Helpers:
  - `read_header_entry()`: runs `$E2UNDO -h` and extracts a named header line.
  - `read_header_offset()`: parses `fs offset`.
  - `read_header_compat()`: parses `compat`.
  - `e2undo_offset_assert()`: compares expected/actual CRC, offset, and compat bit; appends diagnostics to `"$test_name.failed"`.
  - `init_fs()`: creates 1 MiB zero file and builds ext fs with `mke2fs -E offset=524288 -z <undo>`.
- Test cases:
  - `test_e2undo_offset_no_option`
  - `test_e2undo_offset_no_option_remove_offset_header`
  - `test_e2undo_offset_4096`
  - `test_e2undo_offset_0`

### Dependencies
External commands and harness-provided env vars:
- `$E2UNDO`, `$MKE2FS`, `$TUNE2FS`, `$CRCSUM`
- `dd`, `grep`, `cut`, shell arithmetic/conditionals
- Harness vars like `$test_name`, `$TMPFILE`

### Integration Role
Acts as a regression test in e2fsprogs’ test suite for undo-offset semantics:
- Confirms default offset behavior when no `-o` is passed.
- Confirms behavior when header offset feature is removed by a subsequent operation (`tune2fs -z` on extracted image region).
- Confirms explicit `-o 4096` and `-o 0` handling against expected restored layout and persisted header metadata.
- Produces pass/fail marker files (`.ok` / `.failed`) for suite aggregation.

### Risks / Fragility
- Header parsing depends on exact `e2undo -h` text format and field positions (`cut -f2` / `cut -f3`), so output-format changes could cause false failures.
- Uses legacy `[ ... -o ... ]` conditional style; functional but less robust/readable than `||`.
- CRC checks validate file-content outcomes but not finer-grained semantic correctness beyond expected byte ranges.
- Assumes deterministic behavior of tools/options and fixed 1 KiB block geometry in `init_fs`.

### Study Notes
- Key behavioral invariant: undo header may retain `fs offset=524288` and compat bit unless offset feature is intentionally removed in the specific workflow.
- `test_e2undo_offset_no_option_remove_offset_header` is the edge case: expects empty offset field and `compat=0`.
- `-o` affects how target file mapping is interpreted during undo application, while header metadata assertions ensure on-disk undo format consistency.

