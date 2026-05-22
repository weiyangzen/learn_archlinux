# Research: sources/base-system/bash/examples/loadables/mkfifo.c

## Purpose
`mkfifo` builtin creates named pipes with optional explicit mode.

## Important Symbols/Config
- Option `-m mode` accepts octal or symbolic mode.
- Baseline permissions start at `a=rw`, then adjusted by umask and mode expression.

## Dependencies
- `mkfifo`, `umask`, Bash mode parser functions.

## Integration Role
In-process FIFO creation helper for scripts coordinating IPC.

## Risks
- Documentation text appears to contain small copy/paste typo fragments.
- No recursive/path creation support.

## Study Notes
Mode computation mirrors `mkdir` style but with FIFO-specific baseline bits.
