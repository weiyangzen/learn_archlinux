# Research: sources/base-system/bash/examples/loadables/setpgid.c

## Purpose
Implements a loadable `setpgid` builtin that exposes the `setpgid(2)` system call to shell scripts.

## Important symbols/config
- `setpgid_builtin(WORD_LIST *list)`: expects exactly two numeric args (`pid`, `pgrpid`).
- Uses `valid_number` and rejects negative values before casting to `pid_t`.
- Compatibility macro maps to `setpgrp` on very old non-POSIX targets.

## Dependencies
- Bash internals: `builtins.h`, `shell.h`, `common.h`.
- POSIX/libc: `setpgid`, `errno`, `strerror`, `pid_t`.

## Integration role
Allows process-group manipulation directly in Bash without external helper binaries, useful in job-control/process-management scripts.

## Risks
- Direct process-group changes can disrupt job control if misused.
- No range checks beyond negativity; large numeric values rely on implicit `pid_t` cast behavior.

## Study notes
- Clean syscall-wrapper pattern with explicit validation and clear error messaging.
