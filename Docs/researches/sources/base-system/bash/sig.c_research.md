# Research: sources/base-system/bash/sig.c

## Purpose
Implements signal initialization and handling strategy for Bash, including deferred interrupt processing, terminating-signal cleanup, top-level unwinding, and signal-mask restoration.

## Important symbols/config
- Global signal state: `interrupt_state`, `sigwinch_received`, `sigterm_received`, `terminating_signal`, `builtin_catch_sigpipe`.
- Top-level control: `procenv_t top_level`, `sigset_t top_level_mask`, `jump_to_top_level`, `throw_to_top_level`, `top_level_cleanup`, `restore_sigmask`.
- Signal setup: `initialize_signals`, `initialize_terminating_signals`, `reset_terminating_signals`, `initialize_shell_signals`.
- Handlers:
  - `sigint_sighandler`, `termsig_sighandler`/`termsig_handler`, `sigwinch_sighandler`, `sigterm_sighandler`, `sigpipe_handler`.
  - `kill_shell` final termination path including PID-1 namespace fallback logic.
- `set_signal_handler()` wrapper around `sigaction` (POSIX path).

## Dependencies
- Internal: `shell.h`, `trap.h`, `execute_cmd.h`, optional `jobs.h`, readline/history hooks.
- Fallback signal text support via `siglist.h`/`initialize_siglist` when libc lacks `strsignal`.

## Integration role
- Enforces Bash policy of lightweight async handlers plus safe-point unwinds (`QUIT` macro users in other files).
- Coordinates interactive terminal/readline cleanup with control-flow jumps.

## Risks
- Global-state/longjmp behavior can be fragile if callers assume linear control flow.
- Handler reentrancy is guarded (`handling_termsig`) but still sensitive to nested/rapid signal delivery.
- Signal disposition restoration must stay aligned with trap subsystem state.

## Study notes
- Terminating signals are tracked in a table (`terminating_signals[]`) to preserve original handlers and coredump metadata.
- `throw_to_top_level` resets parser/execution context aggressively before jumping.
