# Research: sources/base-system/bash/lib/readline/rlwinsize.h

## Purpose
Portability wrapper to locate `struct winsize` and `TIOCGWINSZ` definitions and declare winsize helper functions.

## Important Symbols / Config
- Conditional includes for `<sys/ioctl.h>`, `<termios.h>`, `<sys/ptem.h>`, etc.
- `tcflow` compatibility macro for specific `M_UNIX` configurations.
- Declarations: `_rl_tcgetwinsize`, `_rl_tcsetwinsize`.

## Dependencies
- Compile-time probes from `config.h`.

## Integration Role
Shared by tty/terminal modules to read and propagate terminal geometry.

## Risks
- Platform probe drift can hide/duplicate winsize definitions.

## Study Notes
- Small wrapper but crucial for robust `SIGWINCH` behavior.
