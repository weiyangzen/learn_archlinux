# Research: sources/base-system/bash/lib/readline/rltty.h

## Purpose
Header for tty-driver-specific includes, special-char struct, and window-size support used by tty code.

## Important Symbols / Config
- Driver includes selected by `TERMIOS_TTY_DRIVER`, `TERMIO_TTY_DRIVER`, `NEW_TTY_DRIVER`.
- `_POSIX_VDISABLE` fallback logic for systems lacking definition.
- `_RL_TTY_CHARS` struct storing relevant terminal special characters.

## Dependencies
- Includes driver headers (`termios.h`/`termio.h`/`sgtty.h`) and `rlwinsize.h`.

## Integration Role
Consumed primarily by `rltty.c` and terminal setup logic to keep platform-specific constants centralized.

## Risks
- Mis-set driver macros can pull wrong header family and break terminal operations.

## Study Notes
- `_RL_TTY_CHARS` fields map directly to key-binding/unbinding logic in `rltty.c`.
