# Research: sources/base-system/bash/lib/readline/rldefs.h

## Purpose
System/portability definitions and utility macros shared by readline sources.

## Important Symbols / Config
- TTY-driver selection macros: `TERMIOS_TTY_DRIVER`, `TERMIO_TTY_DRIVER`, `NEW_TTY_DRIVER`, `NO_TTY_DRIVER`.
- Fallback function aliases: `_rl_stricmp`, `_rl_strnicmp`, `_rl_strpbrk`.
- Editing mode constants: `vi_mode`, `emacs_mode`, `RL_IM_*`.
- Utility macros: `STREQ`, `STREQN`, `RL_STRLEN`, `FREE`, `SWAP`, `savestring`.
- Search-direction constants: `FTO`, `BTO`, `FFIND`, `BFIND`.

## Dependencies
- Includes `config.h` (if configured), libc string headers, `rlstdc.h`, and finally `rlconf.h`.

## Integration Role
Provides cross-platform compile glue and common helpers used throughout readline C modules.

## Risks
- Macro-heavy layer can mask function calls and complicate debugging.
- Incorrect platform detection here cascades into tty/input failures.

## Study Notes
- This is one of the first headers to inspect when porting readline to a new platform.
