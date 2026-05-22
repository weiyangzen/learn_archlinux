# Research: `sources/base-system/bash/trap.h`

## Purpose
Public trap/signal API and constants for Bash trap subsystem. Defines pseudo-signal IDs, sentinel values, decode flags, shared globals, and externally callable trap management functions.

## Important symbols and config
- Signal identity and ranges:
  - `NSIG` fallback default `64` if not provided.
  - Special traps: `DEBUG_TRAP = NSIG`, `ERROR_TRAP = NSIG+1`, `RETURN_TRAP = NSIG+2`, `EXIT_TRAP = 0`.
  - `BASH_NSIG = NSIG+3` total slots.
- Sentinel/utility constants:
  - `NO_SIG`, `DEFAULT_SIG`, `IGNORE_SIG`, `IMPOSSIBLE_TRAP_HANDLER`.
  - Decode flags: `DSIG_SIGPREFIX`, `DSIG_NOCASE`.
- Global state exports:
  - `trap_list[]`, `trapped_signal_received`, `wait_signal_received`, `running_trap`, `trap_return_context`, `trap_saved_exit_value`, `suppress_debug_trap_verbose`.
- API categories:
  - Initialization/execution (`initialize_traps`, `run_pending_traps`, `run_*_trap`).
  - Trap mutation (`set_signal`, `restore_default_signal`, `ignore_signal`, helper `uw_*` functions).
  - State/query helpers (`signal_is_*`, pending trap scanning, signal decode/name).

## Dependencies
- Includes `signal.h`/`bashtypes.h` for `SIG_*` and handler types when needed.
- Consumed broadly by builtins, executor, jobs/signal paths.

## Integration role
- Defines contract that keeps trap management consistent across modules while hiding mode-flag internals in `trap.c`.

## Risks and edge cases
- `NSIG` fallback may diverge from platform reality if build environment is unusual; consumers rely on consistent compile-time value.
- Pseudo-signal indexing means arrays sized to `NSIG` vs `BASH_NSIG` must be used carefully.

## Study notes
- Treat this header as index to the trap subsystem API surface; detailed behavior (race handling, restoration policy) resides in `trap.c`.
