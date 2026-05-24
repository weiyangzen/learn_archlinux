# Research: sources/base-system/util-linux/tests/ts/lsclocks/lsclocks

Source group: `group-009461-1c91d522becb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/lsclocks/lsclocks`

### Purpose
Shell-based test script for `util-linux` `lsclocks`, executed via the util-linux test harness. It validates core listing behavior and selected option paths (time query, dynamic clock, RTC, CPU-specific query), with environment-dependent skips for device-backed tests.

### Important symbols / configuration
- `TS_TOPDIR`, `TS_DESC`: standard harness metadata.
- `. "$TS_TOPDIR"/functions.sh`: imports harness APIs.
- `ts_init "$*"` / `ts_finalize`: global test lifecycle.
- `ts_check_test_command "$TS_CMD_LSCLOCKS"`: ensures test target command exists.
- `ts_check_prog sed`: ensures `sed` exists for normalization.
- `mask_timestamps()`: replaces floating-point timestamps (`N.N`) with `X.X` to stabilize output.
- `NO_DISCOVER="--no-discover-dynamic --no-discover-rtc"`: disables auto-discovery for deterministic baseline.

### Subtests and behavior
- `basic`: runs `lsclocks` with fixed output columns; filters out `CLOCK_AUX` via `grep -v`.
- `time`: checks `--time monotonic`; normalizes timestamp values.
- `dynamic`: if `/dev/ptp0` is readable char device, queries via `--dynamic-clock`; otherwise `ts_skip`.
- `rtc`: if `/dev/rtc0` is readable char device, queries via `--rtc`; otherwise `ts_skip`.
- `cpu`: checks `--cpu 1 --output TYPE,ID,NAME`; stores last line (`tail -1`).

### Dependencies
- Harness: `functions.sh` APIs (`ts_init_subtest`, `ts_finalize_subtest`, `ts_skip`, etc.).
- Runtime tools: `bash`, `sed`, `grep`, `tail`.
- System devices for conditional coverage: `/dev/ptp0`, `/dev/rtc0`.

### Integration role
Acts as a targeted CLI regression test in util-linux’s `ts` framework, balancing deterministic checks (`NO_DISCOVER`, masked timestamps) with optional hardware-backed coverage via conditional subtests.

### Risks / fragility
- `--cpu 1` assumes CPU index `1` exists; may fail on single-CPU environments.
- `tail -1` can hide format/header issues by only checking final row.
- `grep -v CLOCK_AUX` may mask unexpected extra rows if labeling changes.
- Device-based tests depend on host permissions/device presence; coverage may be reduced via skips.

### Study notes
- Good example of making time-based CLI output stable (`mask_timestamps`).
- Demonstrates harness pattern for optional hardware tests (`if ...; then run; else ts_skip`).
- Determinism strategy (`--no-discover-*`) is key when testing tools that auto-detect host resources.

