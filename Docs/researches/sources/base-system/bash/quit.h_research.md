# Research: sources/base-system/bash/quit.h

## Purpose
Provides low-overhead interrupt/termination check macros used across execution paths to defer expensive signal handling until safe points.

## Important symbols/config
- Shared volatile state externs: `interrupt_state`, `terminating_signal`.
- Key macros:
  - `QUIT` (dispatches `termsig_handler` / `throw_to_top_level`)
  - `CHECK_TERMSIG`, `CHECK_WAIT_INTR`, `CHECK_SIGTERM`, `CHECK_WINCH`, `ZRESET`
  - mutators/helpers: `SETINTERRUPT`, `CLRINTERRUPT`, `ADDINTERRUPT`, `DELINTERRUPT`, `LASTSIG`

## Dependencies
- Includes `sig.h` for `sig_atomic_t` and signal-related declarations.

## Integration role
- Cross-cutting safety layer for loops, waits, and builtin/runtime hot paths that must poll async conditions without immediate unsafe longjmp/exit.

## Risks
- Macro semantics rely on global side effects and caller context (e.g., valid wait-jump buffer for `CHECK_WAIT_INTR`).
- Incorrect placement can miss interrupts or invoke top-level unwind at unsafe times.

## Study notes
- This file is effectively an execution-control ABI for interruption in Bash.
