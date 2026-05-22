# Research: sources/base-system/bash/include/shtty.h

## Purpose
TTY abstraction header selecting the active terminal driver API (`termios`, `termio`, or `sgtty`) and declaring shell tty helper routines.

## Important Symbols / Config
- Include guard: `__SH_TTY_H_`.
- Driver selection macros:
  - `TERMIOS_TTY_DRIVER`
  - `TERMIO_TTY_DRIVER`
  - `NEW_TTY_DRIVER`
- Type alias macro: `TTYSTRUCT` (`struct termios`, `struct termio`, or `struct sgttyb`).
- SunOS compatibility handling (`_POSIX_SOURCE` and symbol undefs).
- Exported APIs from `lib/sh/shtty.c`:
  - get/set/save/restore: `ttgetattr`, `ttsetattr`, `ttsave`, `ttrestore`, `ttattr`
  - mutators: `tt_setonechar`, `tt_setnoecho`, `tt_seteightbit`, `tt_setnocanon`, `tt_setcbreak`
  - fd-specific wrappers and fd0 convenience wrappers (`ttfd_*`, `tt*`).

## Dependencies
- Includes `stdc.h` and one of `<termios.h>`, `<termio.h>`, `<sgtty.h>`.
- Driven by configure macros (`HAVE_TERMIOS_H`, `HAVE_TCGETATTR`, etc.).

## Integration Role
Foundation for interactive shell terminal mode transitions (canonical/raw-ish toggles, echo control, cbreak behavior).

## Risks
- Legacy driver branches are difficult to test in modern CI.
- Terminal state save/restore ordering errors at callers can degrade interactive UX.

## Study Notes
- Header comments emphasize mutual exclusivity of several convenience mode switches and syscall overhead tradeoffs.
