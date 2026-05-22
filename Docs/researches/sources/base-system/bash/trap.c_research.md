# Research: `sources/base-system/bash/trap.c`

## Purpose
Core trap/signal runtime for Bash. Manages signal dispositions, trap command strings, pending-trap queueing, and execution of special traps (`EXIT`, `DEBUG`, `ERROR`, `RETURN`) plus real signal handlers.

## Important symbols and config
- Main state:
  - `sigmodes[BASH_NSIG]` flag bitmap per signal/trap.
  - `trap_list[BASH_NSIG]` trap actions (`DEFAULT_SIG`, `IGNORE_SIG`, command string, sentinels).
  - `pending_traps[NSIG]`, `running_trap`, `trap_return_context`, `trap_saved_exit_value`, `wait_signal_received`.
- Key mode flags:
  - `SIG_TRAPPED`, `SIG_IGNORED`, `SIG_HARD_IGNORE`, `SIG_SPECIAL`, `SIG_NO_TRAP`, `SIG_INPROGRESS`, `SIG_CHANGED`, `SIG_ASYNCSIG`.
- Initialization and mapping:
  - `initialize_traps`, `signal_name`, `decode_signal`, `trap_to_sighandler`.
- Trap lifecycle:
  - Set/modify: `set_signal`, `change_signal`, `ignore_signal`, `restore_default_signal`.
  - Reset/restore across forks/subshells: `reset_signal_handlers`, `restore_original_signals`, `restore_traps`, `free_trap_strings`.
- Execution path:
  - Async entry: `trap_handler` -> `set_trap_state`.
  - Dispatch loop: `run_pending_traps`.
  - Special runners: `run_exit_trap`, `_run_trap_internal`, `run_debug_trap`, `run_error_trap`, `run_return_trap`, `run_interrupt_trap`.
- Feature-gated handling:
  - `JOB_CONTROL` + `SIGCHLD` queueing/sentinels.
  - `READLINE` event hook integration.
  - debugger/function-trace interactions.

## Dependencies
- Deep integration with executor/parser/jobs/readline/builtins/signal utility layers (`execute_cmd`, `parser`, `jobs`, `bashline`, etc.).
- Uses `parse_and_execute` and parser-state save/restore to run trap commands safely.
- Relies on global shell execution context (`funcnest`, `sourcenest`, `temporary_env`, `return_catch`, `evalnest`, exit status globals).

## Integration role
- Central async boundary for signal-to-shell-action translation.
- Ensures trap commands execute in controlled shell context while preserving/repairing parser state, pipeline state, temp env, and return semantics.
- Provides process/subshell semantics required by POSIX (hard-ignored signals, reset behavior in async subshell contexts).

## Risks and edge cases
- High race/reentrancy complexity: pending signals may arrive while handlers reset; SIGCHLD paths include explicit sentinel logic to avoid invalid handler reuse.
- Trap commands execute arbitrary shell code; longjmp/return paths require careful restoration of parser/return environments.
- Recursive trap execution bounded by `evalnest` checks, but pathological handler interactions remain high-risk.
- Memory ownership around trap-string mutation during `SIG_INPROGRESS` uses `SIG_CHANGED`; incorrect edits can leak/free invalid pointers.

## Study notes
- For production debugging, follow one signal through: kernel signal -> `trap_handler` -> `pending_traps` -> `run_pending_traps`/special runner.
- Distinguish behavior for real signals vs pseudo-signals (`DEBUG`/`RETURN`/`ERROR`/`EXIT`) because storage is unified but execution policy differs.
