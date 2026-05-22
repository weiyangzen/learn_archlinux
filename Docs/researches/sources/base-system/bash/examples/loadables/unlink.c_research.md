# Research: sources/base-system/bash/examples/loadables/unlink.c

## Purpose
Implements a loadable `unlink` builtin to remove a single directory entry.

## Important symbols/config
- `unlink_builtin(WORD_LIST *list)`: requires one argument-like entry; runs `unlink()` on first word.
- On syscall failure, emits `builtin_error` with strerror text.
- Documentation warns about dangerous directory-use scenarios.

## Dependencies
- Bash internals: `builtins.h`, `shell.h`, `common.h`.
- POSIX/libc: `unlink`, `errno`, `strerror`.

## Integration role
Provides direct syscall-level unlink access from Bash, distinct from higher-level `rm` behavior.

## Risks
- Potentially destructive low-level operation; no safety prompts or recursion controls.
- Only first argument is acted on; extra words are ignored by implementation.

## Study notes
- Designed as sharp tool/example rather than user-friendly file deletion interface.
