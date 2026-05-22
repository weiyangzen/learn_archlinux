# Research: sources/base-system/bash/sig.h

## Purpose
Declares Bash signal interfaces and compatibility macros across POSIX/non-POSIX systems.

## Important symbols/config
- Typedefs/macros: `SigHandler`, `SIGRETURN`, `set_signal_handler` abstraction.
- Signal-mask helpers: `BLOCK_SIGNAL`, `UNBLOCK_SIGNAL`, `BLOCK_CHILD`, `UNBLOCK_CHILD`.
- Extern state flags: `sigwinch_received`, `sigterm_received`, `terminate_immediately`, `builtin_catch_sigpipe`.
- Public APIs from `sig.c`: initialization, top-level unwind helpers, handlers, sigwinch management, `restore_sigmask`.
- Trap integration declarations (`set_sigint_handler`, `trap_handler`, trapped-signal block/unblock APIs).

## Dependencies
- Includes `stdc.h` and `<signal.h>`; expects inclusion after `config.h`.

## Integration role
- Shared signal contract across execution, trap, and parser/runtime code.

## Risks
- Dual-path POSIX/non-POSIX compatibility macros can diverge if not tested on legacy platforms.

## Study notes
- This header defines the primitives that `quit.h` macros rely on for deferred interrupt/termination processing.
