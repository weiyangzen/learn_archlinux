# Research: sources/base-system/util-linux/tests/ts/kill/kill_functions.sh

Source group: `group-009443-2abd7abba40b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/kill/all_processes`
- **Purpose**: Validates `kill` name-based process selection behavior with and without `-a`, and interaction with `-p`.
- **Important symbols/config**:
  - `TS_DESC="all_processes"`, `ts_skip_nonroot` (test requires root context).
  - Uses `TS_CMD_KILL` (optionally forced to external binary via `TS_USE_SYSTEM_COMMANDS=yes`).
  - Creates `HELPER_SYMLINK` to `TS_HELPER_SIGRECEIVE`; kills by basename to exercise name lookup.
- **Dependencies**:
  - Harness: `functions.sh`, `kill_functions.sh`, `ts_*` helpers.
  - Runtime: `/proc` (via `kill_functions.sh` readiness check), `mktemp`, `ln`, `sed`.
- **Integration role**: Covers semantics of process-name targeting, especially “self-owned only” vs “all” behavior (`kill name` expected rc 1; `kill -a name` expected rc 0), plus `-a -p` query behavior.
- **Risks/edge cases**:
  - Sensitive to user/root ownership semantics and platform differences in `kill` exit codes.
  - Readiness polling can race if helper startup is delayed.
- **Study notes**:
  - `sed -i` rewrites random symlink name to stable helper name in logs for deterministic output comparison.

## `sources/base-system/util-linux/tests/ts/kill/decode`
- **Purpose**: Tests signal mask decode/encode logic (`kill -l/-L/-d/--list`) including round-trip and pending/caught/blocked signal reporting.
- **Important symbols/config**:
  - `TS_DESC="decode functions"`.
  - Marks `TS_KNOWN_FAIL=yes` on `s390x` or QEMU (`SIGRTMAX-0/-1` limitation).
  - Local funcs: `decode()`, `signame2num()`, `encode()`, `sort_signals_by_name()`.
- **Dependencies**:
  - Harness helpers and `kill_functions.sh`.
  - External tools: `sed`, `sort`, `tr`, plus `grep`, `cut`, `cat`, `eval`.
  - Helper binary: `TS_HELPER_SIGSTATE` via `coproc` for coordinated signal-state probing.
- **Integration role**: Verifies util-linux `kill` advanced introspection paths, especially real-time signal naming and decoding process signal bitmasks.
- **Risks/edge cases**:
  - Uses dynamic `eval` to build `sed` command; brittle if unexpected output format changes.
  - Heavily output-format dependent (`kill -L`, `kill --list`, `kill -d` parsing).
- **Study notes**:
  - Contains glibc/NPTL RT signal offset handling: strips reserved RT slots from decoded output before sorting/compare.

## `sources/base-system/util-linux/tests/ts/kill/kill_functions.sh`
- **Purpose**: Shared helper logic for kill tests; enforces `/proc` availability and helper-process readiness.
- **Important symbols/config**:
  - Global guard: `test -d /proc || ts_skip`.
  - `check_test_sigreceive(pid)`: polls `/proc/$pid/status`, reads `SigCgt`, checks bit for `SIGHUP`.
- **Dependencies**:
  - `/proc/$pid/status`, `awk`, shell arithmetic on hex bitmask.
  - `ts_skip` from harness.
- **Integration role**: Central synchronization primitive used by multiple tests before sending signals, reducing race-induced flakiness.
- **Risks/edge cases**:
  - Assumes `SigCgt` formatting and signal bit position semantics.
  - If `/proc/$pid/status` briefly missing, fallback is heuristic (`sleep 2`, set success path).
- **Study notes**:
  - Return convention is inverted from typical predicate style: returns `1` when helper is considered ready, and callers explicitly test for `-eq 1`.

## `sources/base-system/util-linux/tests/ts/kill/name_to_number`
- **Purpose**: Ensures signal names accepted by `kill` map to expected numeric signal outcomes.
- **Important symbols/config**:
  - Iterates over `"$TS_CMD_KILL" -L` output, tracks `EXPECTED` numeric code from numeric tokens.
  - Skips special cases: `SEGV` under ASAN, `STOP`, `KILL`, and sometimes `RTMAX`.
  - Handles aliases `RTMIN -> RTMIN+0`, `RTMAX -> RTMAX-0`.
- **Dependencies**:
  - `TS_HELPER_SIGRECEIVE`, `kill_functions.sh`, QEMU detection (`ts_runs_on_qemu`), `uname -m`.
- **Integration role**: Broad compatibility sweep across signal-name parsing path in `kill`.
- **Risks/edge cases**:
  - Coupled to exact token ordering/format of `kill -L`.
  - Architecture/virtualization-specific exceptions can hide regressions if over-broad.
- **Study notes**:
  - Uses helper symlink basename to test name-based target selection while varying signal spec syntax.

## `sources/base-system/util-linux/tests/ts/kill/options`
- **Purpose**: Validates equivalent signal-option syntaxes (`-s`, `--signal`, numeric short form, named short form).
- **Important symbols/config**:
  - `try_option()` starts helper, sends signal via provided option args, expects helper exit code `1` (HUP).
  - Tested forms: `-s 1`, `--signal 1`, `--signal HUP`, `--signal SIGHUP`, `-1`, `-HUP`, `-SIGHUP`.
- **Dependencies**:
  - Harness + `TS_HELPER_SIGRECEIVE` + `kill_functions.sh`.
- **Integration role**: CLI compatibility test for user-facing option parser behavior.
- **Risks/edge cases**:
  - Exit-code assertion assumes helper’s signal-to-exit mapping remains stable.
  - Limited to one signal family (HUP/1), so parser bugs on others may go undetected.
- **Study notes**:
  - Good minimal regression target for command-line parsing refactors.

## `sources/base-system/util-linux/tests/ts/kill/pidfdino`
- **Purpose**: Tests PIDFD inode-qualified target syntax `PID:PIDFD_INO` in `kill`.
- **Important symbols/config**:
  - `TS_DESC="pidfdino"`.
  - Kernel gate: `ts_kernel_ver_lt 6 9` marks `TS_KNOWN_FAIL=yes` (pidfs availability).
  - Uses helper `TS_HELPER_KILL_PIDFDINO` to compute pidfd inode for a spawned process.
- **Dependencies**:
  - Standard harness + `TS_HELPER_SIGRECEIVE` + `TS_HELPER_KILL_PIDFDINO` + `kill_functions.sh`.
  - `ts_skip_exitcode_not_supported` handles unsupported helper/platform exit path.
- **Integration role**: Exercises new kernel/userspace integration path for safer process targeting (PID reuse-resistant identifier pair).
- **Risks/edge cases**:
  - Strong kernel feature dependency; behavior varies across environments.
  - Race between collecting pidfd inode and signaling if target exits quickly.
- **Study notes**:
  - Reuses same option matrix as `options`, isolating target-spec change as main variable.

## `sources/base-system/util-linux/tests/ts/kill/print_pid`
- **Purpose**: Validates `kill -p <name>` PID lookup output for process name.
- **Important symbols/config**:
  - Spawns helper via symlink; captures `KILL_PID=$("$TS_CMD_KILL" -p "<name>")`.
  - Compares with actual spawned `TEST_PID`, then sends HUP (`-1`) and checks exit status.
- **Dependencies**:
  - Harness, `TS_HELPER_SIGRECEIVE`, `kill_functions.sh`.
- **Integration role**: Confirms process-name query mode (`-p`) returns expected PID and is consistent with subsequent signaling.
- **Risks/edge cases**:
  - Name collisions could return multiple PIDs on busy systems; test assumes unique helper basename.
  - Output formatting assumptions for `kill -p` (single PID, no decoration).
- **Study notes**:
  - Uses randomized symlink basename to reduce collision probability.

## `sources/base-system/util-linux/tests/ts/kill/queue`
- **Purpose**: Tests queued signal payload delivery using `kill --queue <val>`.
- **Important symbols/config**:
  - Sends `-1 --queue 42` to helper and expects process exit code `42`.
  - `all_ok` gate emits canonical success marker.
- **Dependencies**:
  - Harness, `TS_HELPER_SIGRECEIVE`, `kill_functions.sh`.
- **Integration role**: Verifies sigqueue-style value propagation through util-linux `kill` frontend.
- **Risks/edge cases**:
  - Depends on helper implementation mapping `si_value` to exit code.
  - Exit-code truncation/modulo behavior could vary if values exceed shell status range (not an issue here at 42).
- **Study notes**:
  - Focused single-case test; useful baseline but not exhaustive for payload range/negative values.

