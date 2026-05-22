# Research: sources/base-system/bash/lib/readline/rltty.c

## Purpose
TTY preparation/restoration and terminal mode control for interactive readline sessions.

## Important Symbols / Config
- Primary APIs: `rl_prep_terminal`, `rl_deprep_terminal`, `rl_tty_set_echoing`, `rl_tty_set_default_bindings`, `rl_tty_unset_default_bindings`.
- Flow control commands: `rl_restart_output`, `rl_stop_output`.
- Internal mode tracking: `terminal_prepped` with `TPX_PREPPED/TPX_BRACKPASTE/TPX_METAKEY` flags.
- Platform-specific settings functions for BSD (`sgtty`) and POSIX (`termios/termio`) branches.
- Signal-related helpers: `_rl_disable_tty_signals`, `_rl_restore_tty_signals`.

## Dependencies
- Headers: `rldefs.h`, `rltty.h`, `readline.h`, `rlprivate.h`, ioctl/tty system headers.
- Uses signal block helpers from `signals.c` and screen size helpers from terminal module.

## Integration Role
Critical boundary between readline logic and terminal device behavior; controls canonical mode, echo, special chars, bracketed paste mode, and key bindings derived from tty chars.

## Risks
- Strong platform branching increases regression risk on less-tested OS/driver combinations.
- Incorrect prep/deprep ordering can leave terminal in broken state after crashes/signals.
- Interaction with job control/signals (`SIGTTOU`, backgrounding) is subtle.

## Study Notes
- Always analyze with matching `rldefs.h` driver-selection macros to understand active code path.
