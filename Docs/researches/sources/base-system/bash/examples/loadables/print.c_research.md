# Research: sources/base-system/bash/examples/loadables/print.c

## Purpose
Ksh93-style `print` builtin clone for formatted and escaped output control.

## Important Symbols/Config
- Options include `-f format` (delegates to `printf_builtin`), `-u fd`, `-n`, raw modes `-r/-R`, etc.
- `printargs` uses `ansicstr` to interpret escape sequences unless raw mode selected.
- Handles output stream duplication for non-stdout fds.

## Dependencies
- Bash `printf_builtin`, getopt wrappers, string expansion helpers.

## Integration Role
Compatibility utility for ksh-oriented scripts and richer output formatting in Bash.

## Risks
- Option parsing has compatibility quirks (special `-R` handling path).
- File descriptor handling via `fdopen(dup(fd))` can fail silently if fd invalid.

## Study Notes
Good example of builtin-to-builtin delegation (`print` -> `printf_builtin`).
