# Research: sources/base-system/coreutils/tests/timeout/timeout-large-parameters.sh

Source group: `group-001230-9ff79f8ac3b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/timeout/init-parent.sh`

- **Purpose**: Reproduces and guards against a regression where `timeout` exited immediately when its parent process was PID 1 (init), common in container entrypoints.
- **Important symbols/config**
  - `newpids() { unshare --pid --fork --map-root-user "$@"; }`: runs command in new PID namespace so parent can be namespace init.
  - `newpids true || skip_ ...`: hard capability gate.
  - `newpids timeout .1 sleep 10` then `test $? = 124`: asserts real timeout behavior.
- **Dependencies**: `tests/init.sh` harness (`skip_`, `Exit`, `fail`), `unshare`, `timeout`, `sleep`.
- **Integration role**: Namespace/container-specific behavior test for `timeout`; complements generic functional tests.
- **Risks**: Environment variability (user namespace/PID namespace restrictions) causes skips; not a full matrix for all container runtimes.
- **Study notes**: Key invariant is exit code `124` under PID-1 parent condition, not immediate/incorrect exit.

## `sources/base-system/coreutils/tests/timeout/timeout-blocked.pl`

- **Purpose**: Verifies `timeout` still works when parent process blocks `SIGALRM`.
- **Important symbols/config**
  - `POSIX::SigSet->new(SIGALRM)` + `sigprocmask(SIG_BLOCK, ...)`: simulates inherited blocked alarm signal.
  - `@Tests`: single case `['block-alrm', ".1 sleep 10", {EXIT => 124}]`.
  - `run_tests(...)`: standard Perl test runner interface in coreutils tests.
- **Dependencies**: Perl, `POSIX` module, test harness utilities (`CuSkip`, `run_tests`), `timeout`.
- **Integration role**: Signal-mask inheritance regression/robustness check, especially for alarm-based timeout logic.
- **Risks**: If harness helpers are missing or Perl POSIX behavior differs, test skips/fails for infra reasons.
- **Study notes**: Demonstrates correctness requirement independent of parent signal mask state.

## `sources/base-system/coreutils/tests/timeout/timeout-group.sh`

- **Purpose**: Stress-tests process-group/session and signal-propagation behavior of `timeout`, including abnormal termination and nested timeouts.
- **Important symbols/config**
  - Requires `require_trap_signame_`, `require_kill_group_`, `setsid`.
  - Builds helper scripts:
    - `timeout.cmd`: traps `USR1`, marks `sig.received`, loops until signaled/timeout.
    - `group.sh`: ignores `USR1`, resets with `env --default-signal=USR1`, runs `timeout -v --foreground`.
  - Uses `kill -USR1 -- -$pid` to signal whole process group.
  - Linux conditional via `HAVE_PRCTL` checks child cleanup when parent `timeout` is SIGKILLed.
  - Cascaded timeout test: `timeout -sALRM 30 timeout -sUSR1 25 ./timeout.cmd 20`.
- **Dependencies**: shell signal/trap semantics, `setsid`, `kill`, `env --default-signal`, `retry_delay_`, `CONFIG_HEADER`, `timeout`.
- **Integration role**: High-value behavioral test for foreground mode, group signaling, PRCTL-linked cleanup, and nested monitor chains.
- **Risks**: Timing/race sensitivity (polling windows), platform-specific signal semantics, possible flaky behavior under load.
- **Study notes**: Encodes subtle contract: timeout must propagate/handle terminating signals correctly across group boundaries and nested invocations.

## `sources/base-system/coreutils/tests/timeout/timeout-large-parameters.sh`

- **Purpose**: Validates large/overflow-prone duration parsing and behavior, separated due to kernel time overflow edge cases.
- **Important symbols/config**
  - `getlimits_` provides `TIME_T_OFLOW`, `UINT_OFLOW`, `LDBL_MAX`.
  - Detects immediate-fire kernel bug: `timeout $TIME_T_OFLOW sleep 3`; skips if wrongly times out with `124`.
  - Accepts large values and scientific notation (`2.34e+5d`).
  - Validates negative overflow handling: `returns_ 125 timeout -- -$LDBL_MAX sleep 0`.
- **Dependencies**: harness limit discovery, platform timer behavior, `timeout`.
- **Integration role**: Numeric parsing and large-range safety coverage distinct from ordinary parameter checks.
- **Risks**: Some checks are intentionally racy; kernel implementation quirks can cause skip-based uncertainty.
- **Study notes**: Distinguishes parser/runtime validation from OS timer-path anomalies.

## `sources/base-system/coreutils/tests/timeout/timeout-parameters.sh`

- **Purpose**: Validates option/argument parsing, error classification, and command execution-status mapping.
- **Important symbols/config**
  - Invalid duration forms and suffixes must return `125`.
  - Invalid `--kill-after` and `--signal` also return `125`.
  - Extremely tiny positive duration (`1e-10000`) rounds up and should still timeout (`124`).
  - Command errors:
    - not executable: `126`
    - not found: `127`
- **Dependencies**: `tests/init.sh`, `getlimits_`, `env`, shell execution semantics.
- **Integration role**: Canonical parser/exit-code conformance test for CLI contract.
- **Risks**: Minor platform differences in command-exec diagnostics could affect edge outcomes.
- **Study notes**: Exit code taxonomy here is central: `125` internal/usage, `126/127` exec path errors, `124` timeout.

## `sources/base-system/coreutils/tests/timeout/timeout.sh`

- **Purpose**: Core functional suite for normal operation, timeout behavior, status propagation, verbose diagnostics, and signal handling.
- **Important symbols/config**
  - Baselines: success (`timeout 10 true`), suffix acceptance (`1d`), disabled timeout (`0`).
  - Exit propagation (`returns_ 2 ...`) and timeout default (`124`).
  - `--preserve-status` alters timeout status behavior (test expects non-124 result path).
  - Kill-delay scenarios with `-s0 -k1` and `--foreground`.
  - Parent CHLD trap immunity check via subshell+`exec`.
  - Reparenting/orphan group corner case using `setsid`.
  - Verbose output golden file check (`exp` vs stderr sans `Killed` noise).
  - SIGPIPE handling/proper termination propagation and ignored-signal behavior.
- **Dependencies**: `require_trap_signame_`, `setsid` (optional branch), `sed`, `compare`, shell pipeline semantics.
- **Integration role**: Primary regression net for `timeout`; many specialized tests build on these guarantees.
- **Risks**: Timing and signal behavior can vary by OS/shell; some assertions are sensitive to external process noise/messages.
- **Study notes**: This file defines most user-visible contract details for `timeout` (status codes, signal/verbose semantics, and robustness around parent/child signal state).

