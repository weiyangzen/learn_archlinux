# File Research: sources/base-system/bash/lib/sh/winsize.c

## Purpose
Handles terminal window-size retrieval and propagates size changes to shell/readline state.

## Important Symbols/Config
- `tcgetwinsize` fallback (if missing)
- `get_new_window_size(int from_sig, int *rp, int *cp)`
- `input_tty()` macro selects shell tty or `stderr`

## Dependencies
- `ioctl(TIOCGWINSZ)` / `tcgetwinsize`
- Shell globals/functions: `shell_tty`, `sh_set_lines_and_columns`
- Optional readline integration: `rl_set_screen_size`

## Integration Role
Bridges kernel terminal geometry and interactive shell UI behavior.

## Risks
- Signal-time invocations require caution with external dependencies.
- Platform header/layout variance is high (many conditional includes).

## Study Notes
Most complexity is portability scaffolding to locate `struct winsize` and ioctls.
