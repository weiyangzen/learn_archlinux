# Research: sources/base-system/procps/testsuite/config/unix.exp

Source group: `group-004393-cf984e0a3442`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/testsuite/config/unix.exp`

### Purpose
Shared Expect/Tcl test harness utilities for procps-ng Unix tests. It standardizes locale, derives source/build roots, defines reusable regexes for `--help/--version` output, and provides common process lifecycle + assertion helpers used across many tests.

### Important Symbols / Configuration
- `env(LC_ALL) = "C"`: forces deterministic English output for regex matching.
- `regexp "(.*\/)testsuite" $objdir objdir topdir`: computes `topdir` from DejaGNU `objdir`.
- Usage regex constants:
  - `usage_help`
  - `usage_version`
  - `usage_man`
- Version helpers:
  - `procps_v_version tool` parses `"$toolpath -V"` output `from procps-ng X.Y...`.
  - wrappers: `free_version`, `kill_version`, `pgrep_version`, `pkill_version`, `pmap_version`, `pwdx_version`, `sysctl_version`, `uptime_version`, `vmstat_version`, `w_version`.
- Expect assertion helpers:
  - pass/fail flow: `expect_pass`, `expect_fail`, `expect_continue`, `expect_blank`, `expect_blank_continue`
  - structured output: `expect_table`, `expect_table_dsc` (descending check via capture group 1)
  - process status/exit: `is_spawn_id_dead`, `expect_pipeproc_pass`, `expect_spawn_retval`
- Test process fixtures:
  - generic kill: `kill_process`
  - spawn/cleanup helpers for special fixtures:
    - `make_pipeproc` / `kill_pipeproc`
    - `make_testproc` / `kill_testproc`
    - `make_testshm_proc` / `kill_testshm_proc`
    - `make_schedbatch_proc` / `kill_schedbatch_proc`
    - `make_zombie_proc` / `kill_zombie_proc`
  - `get_tty` extracts tty name from `tty`.

### Dependencies
- Expect/Tcl runtime (`spawn`, `expect`, `send`, `wait`, `catch`, regex handling).
- DejaGNU test APIs (`pass`, `fail`, `unsupported`, `warning`, `perror`, `clone_output`).
- External binaries/utilities: `/bin/sh`, `kill`, `mktemp`, `ln`, `readlink`, `/usr/bin/getconf`, `tty`.
- Procps test binaries and tools under `${topdir}/src/...` and `${topdir}/testsuite/...`:
  - `test_process`, `test_shm`, `test-schedbatch`, `test-zombie`, and target tool executables.

### Integration Role
This file is effectively the common library for Unix-side procps tests. Individual test scripts can source it and call these procedures to:
- create predictable test fixtures/process states,
- assert command output/ordering patterns,
- verify exit statuses,
- and clean up spawned resources consistently.

### Risks / Fragility
- Hardcoded paths (`/bin/sh`, `/usr/bin/getconf`) reduce portability on nonstandard layouts.
- `mktemp -u` in `make_testproc` is race-prone (name chosen before creation).
- Version regex assumes stable `-V` string format (`from procps-ng ...`).
- `expect_table_dsc` compares captured values numerically; malformed/non-numeric captures may misbehave.
- Cleanup relies on successful `kill`; failures only warn, so leaked processes are possible.
- Some helpers depend on timing/EOF behavior and can be flaky under load.

### Study Notes
- Understand global state usage (`topdir`, `pipeproc_spawnid`, PIDs, shm identifiers): tests are stateful.
- `make_testproc` deliberately builds a near-`ARG_MAX` argument to stress matching behavior.
- `expect_spawn_retval` waits for EOF before `wait` to avoid races; this is a key pattern for reliable exit-code assertions.
- Distinguish `spawn` PID vs `spawn_id` handling when extending helpers.

