# Research: sources/base-system/bash/examples/loadables/tty.c

## Purpose
Implements a loadable `tty` builtin that reports terminal name for stdin or silent-check mode.

## Important symbols/config
- `tty_builtin(WORD_LIST *list)`: parses `-s` for status-only output suppression.
- Calls `ttyname(0)` and returns success iff stdin is a terminal.
- Prints `not a tty` when not in silent mode and tty is unavailable.

## Dependencies
- Bash internals: `builtins.h`, `shell.h`, `bashgetopt.h`, `common.h`.
- libc/POSIX: `ttyname`, stdio.

## Integration role
Allows scripts/functions to determine TTY attachment in-process and optionally avoid output while using exit status.

## Risks
- Depends on fd `0`; redirected stdin changes behavior regardless of controlling terminal state elsewhere.

## Study notes
- Mirrors traditional `tty` CLI semantics closely with compact implementation.
