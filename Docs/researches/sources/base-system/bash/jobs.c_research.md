# Research: sources/base-system/bash/jobs.c

## Purpose
Implements Bash job control runtime: child creation, process-group/terminal management, SIGCHLD reaping, job table lifecycle, notifications, and wait semantics (`wait`, `fg`, `bg`, async pipelines, process substitution bookkeeping).

## Important symbols and configuration
- Core globals: `jobs`, `js` (`struct jobstats`), `shell_pgrp`, `terminal_pgrp`, `pipeline_pgrp`, `last_made_pid`, `last_asynchronous_pid`, `job_control`, `running_in_background`.
- Child/job state transitions:
  - `make_child`, `start_pipeline`, `stop_pipeline`, `delete_job`, `cleanup_dead_jobs`.
  - `waitchld`, `wait_for`, `wait_for_single_pid`, `wait_for_job`, `wait_for_any_job`.
- Signal integration:
  - `sigchld_handler`, `wait_sigint_handler`, `run_sigchld_trap`, `initialize_job_signals`.
- Terminal handoff:
  - `give_terminal_to`, `maybe_give_terminal_to`, `get_tty_state`, `set_tty_state`, `initialize_job_control`.
- Status retention for POSIX child limits:
  - `bgp_add/search/delete/clear`, `set_maxchild`, `mark_dead_jobs_as_notified`.
- Key build-time toggles: `JOB_CONTROL`, `PROCESS_SUBSTITUTION`, `COPROCESS_SUPPORT`, `PGRP_PIPE`, `READLINE`, `ARRAY_VARS`, `RECYCLES_PIDS`.

## Dependencies
- Internal headers/modules: `jobs.h`, `shell.h`, `execute_cmd.h`, `trap.h`, `parser.h`, `flags.h`, builtins (`wait` integration), process-substitution/coproc helpers.
- Platform APIs: `fork`, `waitpid/wait3`, `setpgid/getpgrp`, `tcsetpgrp/tcgetpgrp`, tty ioctls, signals.

## Integration role
This is the authoritative implementation for interactive shell process orchestration. It synchronizes parser/executor-created pipelines with runtime job metadata and exposes APIs consumed by builtins (`jobs`, `fg`, `bg`, `wait`) and execution paths.

## Risks and edge cases
- Heavy async/signal complexity (`SIGCHLD`, `SIGINT`) and race-avoidance via signal masks/queue counters.
- PID reuse hazards mitigated via dead-job compaction and `bgpids` hash+ring status store.
- Behavior differs by mode (interactive vs non-interactive, POSIX mode, job-control on/off), so regressions are often mode-specific.

## Study notes
- Read with `jobs.h` first, then follow lifecycle: `make_child` -> `stop_pipeline` -> `waitchld` -> `set_job_status_and_cleanup` -> notification/cleanup.
- `jobs_list_frozen` is crucial for trap safety (prevents destructive mutation during trap execution).
