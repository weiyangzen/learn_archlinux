# Research: sources/base-system/bash/nojobs.c

## Purpose
Implements non-job-control child management fallback: process tracking, waits, and minimal terminal/signal hooks for builds/modes where full job control is disabled.

## Important symbols and configuration
- Declares job-control-off globals (`job_control = 0`, `want_job_notifications = 0`, `running_in_background = 0`).
- Process table model: `struct proc_status pid_list[]` with flags (`PROC_RUNNING`, `PROC_NOTIFIED`, `PROC_ASYNC`, `PROC_SIGNALED`).
- Core lifecycle:
  - `make_child`, `wait_for`, `wait_for_single_pid`, `wait_for_background_pids`, `cleanup_dead_jobs`, `reap_dead_jobs`.
- Signal behavior:
  - custom `wait_sigint_handler` for script waits and `wait` builtin semantics.
- TTY stubs/simplifications:
  - `give_terminal_to` and many job-list APIs return no-op defaults.
- Compatibility wrappers and conditional branches for `waitpid`, `siginterrupt`, process substitution, coprocess support.

## Dependencies
- Shares `jobs.h` contract and multiple shell signal/trap/execute helpers, but deliberately avoids process-group orchestration found in `jobs.c`.

## Integration role
Drop-in backend selected when full job control is unavailable/disabled, preserving API compatibility for executor and builtins.

## Risks and study notes
- Semantics differ from `jobs.c` (no real job table, no fg/bg states), so caller assumptions about job IDs or terminal pgrp are invalid here.
- PID list growth and cleanup strategy still matter for long-running non-interactive shells.
