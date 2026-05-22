# Research: sources/base-system/bash/examples/loadables/rmdir.c

## Purpose
Implements a simple loadable `rmdir` builtin that removes empty directories named on the command line.

## Important symbols/config
- `rmdir_builtin(WORD_LIST *list)`: validates options and iterates over directory arguments.
- Uses `no_options(list)`; any options are rejected.
- Per-argument failure prints `builtin_error` and sets nonzero status.

## Dependencies
- Bash internals: `builtins.h`, `shell.h`, `common.h`.
- POSIX/libc: `rmdir`, `errno`, `strerror`.

## Integration role
Offers an in-shell equivalent of external `rmdir` for basic empty-directory cleanup workflows.

## Risks
- No flags for parents/ignore-fail/non-empty handling; behavior is strict and minimal.
- Non-empty directories fail directly without recursion.

## Study notes
- Very small wrapper; useful baseline example for one-syscall loadables.
