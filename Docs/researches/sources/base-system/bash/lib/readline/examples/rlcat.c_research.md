# Research: sources/base-system/bash/lib/readline/examples/rlcat.c

## Purpose
`cat`-like program that uses Readline interactively when stdin is a TTY, otherwise falls back to standard file copy behavior.

## Important Symbols/Config
- Mode switch: if non-tty input, filename args, or `-N`, executes `stdcat()` path.
- Interactive path:
  - `rl_variable_bind("editing-mode", ...)` chooses vi/emacs from `-V/-E`.
  - Reads lines with `readline("")`, adds history for non-empty input, echoes line.
- `-v` in copy mode prints non-printing ASCII via `rl_untranslate_keyseq(c)`.

## Dependencies
- Readline/history APIs for interactive mode.
- Standard stdio file-copy path (`fopen`, `getc`, `putchar`).

## Integration Role
Bridges normal Unix stream processing with Readline-powered TTY editing, demonstrating conditional interactive enablement.

## Risks
- `-v` behavior is limited to ASCII checks (`isascii`) and may not represent multibyte locales clearly.
- Uses Readline helper (`rl_untranslate_keyseq`) outside strict keymap context; output format is utility-specific.

## Study Notes
- Useful pattern for tools that should be script-friendly by default but richer in interactive sessions.
