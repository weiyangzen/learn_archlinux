# Research: sources/base-system/util-linux/tests/ts/fadvise/drop

Source group: `group-009419-d922ec0af5db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/fadvise/drop`

### Purpose
Regression/behavior test for util-linux `fadvise` CLI that validates dropping file-backed page cache regions and observes results with `fincore`. It exercises full-file and range-based cache eviction paths.

### Important symbols and configuration
- `TS_TOPDIR`, `TS_DESC`: test metadata and harness root.
- Harness calls:
  - `. "$TS_TOPDIR"/functions.sh`
  - `ts_init`, `ts_finalize`, `ts_skip`, `ts_cd`
  - `ts_check_test_command` for `TS_CMD_FADVISE`, `TS_CMD_FINCORE`, `TS_CMD_FINDMNT`
  - `ts_check_prog` for `dd`, `sleep` (note: `sleep` is checked but unused in this file)
- Test parameters:
  - `FILE="ddtest"`, `BS=65536`, `COUNT=8` (512 KiB file total)
- Filesystem gate:
  - Uses `findmnt` to get `FSTYPE` for `$PWD`
  - Skips on `tmpfs`, `overlay`, or empty fs type because `fincore` behavior is unsupported/unreliable there
- Local helpers:
  - `create_file()`: `dd if=/dev/zero ... conv=fsync` to produce deterministic on-disk file
  - `do_fincore()`: emits `RES,SIZE,FILE` for cache residency snapshot

### Dependencies
- External commands: `fadvise`, `fincore`, `findmnt`, `dd` (and checked `sleep`).
- Kernel/filesystem behavior for page cache residency and eviction semantics.
- util-linux test harness (`functions.sh`, `TS_*` environment).

### Integration role
Part of `tests/ts/fadvise` suite. It validates CLI option handling and runtime behavior for:
- whole-file drop,
- `--offset`,
- `--length`,
- combined `--offset` + `--length`,
- descriptor-driven operation via `--fd 42` with `42<"$FILE"`.

Outputs are redirected to harness artifacts (`$TS_OUTPUT`, `$TS_ERRLOG`) for golden comparison/reporting.

### Risks and edge cases
- Environment-sensitive: cache residency checks can vary with kernel/fs specifics.
- Explicit skip for `tmpfs`/`overlay` avoids known false results, but also limits coverage in containerized CI.
- Potential fragility if `fincore` output format changes.
- Unused `sleep` check may indicate stale scaffolding or a removed timing workaround.

### Study notes
- `conv=fsync` is used to stabilize file state before cache tests.
- Recreating the file before each scenario resets baseline.
- Exit status from each `fadvise` invocation is logged (`echo status: $?`) to validate both effect and command success path.

