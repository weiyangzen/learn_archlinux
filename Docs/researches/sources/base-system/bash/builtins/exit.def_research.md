# Research: sources/base-system/bash/builtins/exit.def

Purpose: Implements `exit` and `logout` builtins, including job-control safety checks and logout-file execution.

Important symbols/config:
- Entrypoints: `exit_builtin`, `logout_builtin`, shared `exit_or_logout`, helper `bash_logout`.
- Uses `get_exitstat` (from common helpers) and trap-aware status selection (`trap_saved_exit_value` path).
- Tracks one-time logout sourcing with static `sourced_logout`.

Dependencies:
- Job-control integration (`jobs`, stopped/running checks, `list_all_jobs`).
- Trap/execution integration (`jump_to_top_level(EXITBLTIN)`, `running_trap`).
- Uses `maybe_execute_file` for `~/.bash_logout` and optional system logout script.

Integration role:
- Final shell termination gate for explicit user exits and login-shell logout flow.

Risks:
- Job-check behavior depends on interactive/job-control/check-options state; user experience regressions are easy if altered.
- Trap/exit-status interaction is subtle and POSIX-driven.

Study notes:
- Important to validate with scenarios including running/stopped jobs, traps, and login vs non-login shells.
