# Research: sources/base-system/bash/builtins/exec.def

Purpose: Implements `exec` builtin that replaces current shell process image or applies redirections when no command is given.

Important symbols/config:
- `exec_builtin`; helper `mkdashname`.
- Options: `-c` (clean env), `-l` (login-style argv0), `-a name` (custom argv0).
- Globals: `exec_argv0`, `no_exit_on_failed_exec`.
- Execution via `shell_execve`; handles PATH lookup, environment preparation, signal/job-control resets.

Dependencies:
- Integrates with command search (`search_for_command`), export env, history save, signal/trap reset, job-control teardown/restart.

Integration role:
- Process-transition boundary for shell; ensures shell-level bookkeeping before and after failed `exec` attempts.

Risks:
- Failure-path behavior differs for interactive/non-interactive and subshell contexts (`execfail` semantics).
- Signal/job-control state restoration correctness is critical after failed replacement.

Study notes:
- Useful reference for shell lifecycle transitions and environment-level semantics around process replacement.
