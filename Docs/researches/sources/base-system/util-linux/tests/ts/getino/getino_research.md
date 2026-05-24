# Research: sources/base-system/util-linux/tests/ts/getino/getino

Source group: `group-009434-00c711299d44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/getino/getino`

### Purpose
This is a util-linux test harness script for `getino`, validating that it can:
- Resolve inode IDs for PIDs and namespace handles.
- Handle basic argument patterns (`single`, `multiple`, invalid PID, `--print-pid`).
- Detect namespace inode changes when entering new namespaces via `unshare`.

### Important symbols / configuration
- `TS_TOPDIR`, `TS_DESC`: test suite metadata/bootstrap.
- `. "$TS_TOPDIR/functions.sh"`: imports common test framework helpers.
- `ts_skip_nonroot`: test requires root.
- `ts_check_test_command`/`ts_check_prog`: hard dependency checks for:
  - `TS_CMD_GETINO`, `TS_CMD_UNSHARE`, `TS_CMD_RUNUSER`, `TS_HELPER_STRERROR`, `stat`.
- `TS_USE_SYSTEM_COMMANDS`: if `yes`, forces external `kill` path (`which kill`) to avoid shell builtin.
- `ts_kernel_ver_lt 6 9` => `TS_KNOWN_FAIL="yes"`:
  - marks expected failure on kernels before 6.9 (pidfs-related comment).

### Core test flow
- Basic functional subtests:
  - `single-pid`, `multiple-pids`, `invalid-pid`, `print-pid-option`.
- Namespace capability gate:
  - `getino --ipcns $$` must work or namespace tests are skipped.
- `do_ns_check(ns_name, unshare_opts)`:
  - Reads current namespace inode via `getino`.
  - Enters new namespace with `unshare` and re-reads inode.
  - Fails if inode is unchanged.
- Runs per-namespace subtests:
  - `ipcns`, `netns`, `mntns`, `utsns`, `timens`, `pidns`, `cgroupns`.
- `userns` special handling:
  - Uses `runuser` to execute unshare as owner of `getino`.
  - If `EACCES` appears in error log, test is skipped (permission limitation).

### Dependencies
- Kernel namespace support and `/proc/self/ns/*` entries.
- Kernel behavior around pidfs (>= 6.9 expectation).
- util-linux test framework (`functions.sh`, `ts_*` helpers).
- External commands: `stat`, `unshare`, `runuser`, helper strerror utility.

### Integration role
- Acts as a conformance/regression test in util-linux test suite (`ts` framework).
- Verifies `getino` correctness across namespace types and argument modes.
- Encodes environment-aware skip/known-fail logic to keep CI signal meaningful across kernels/configs.

### Risks / fragility
- `TS_KNOWN_FAIL` for older kernels may mask unrelated regressions on those systems.
- Error log is appended (`2>>"$TS_ERRLOG"`); stale `EACCES` text could affect later skip logic if logs are not isolated per subtest.
- Namespace tests are highly environment-dependent (container restrictions, disabled namespaces, userns policy).
- `do_ns_check` assumes inode change is always expected for each `unshare` mode; kernel/container edge cases may create false failures/skips.

### Study notes
- Good reference for how util-linux `ts_*` harness models pass/fail/skip semantics.
- Demonstrates cross-namespace validation pattern: “baseline inode vs unshared inode”.
- `userns` branch is a useful pattern for permission-sensitive namespace testing.

