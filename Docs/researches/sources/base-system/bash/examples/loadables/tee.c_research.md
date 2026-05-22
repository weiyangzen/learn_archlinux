# Research: sources/base-system/bash/examples/loadables/tee.c

## Purpose
Implements a loadable `tee` builtin that copies stdin to stdout and optionally to one or more files.

## Important symbols/config
- `tee_builtin(WORD_LIST *list)`: parses `-a` (append) and `-i` (ignore interrupts).
- Output target list represented by linked struct `FLIST` (`fd`, `fname`, `next`).
- Buffer constant: `TEE_BUFSIZE` (`8192`).
- Reads from fd `0`; writes each chunk to all open outputs with partial-write loop.
- Increments global `interrupt_immediately` when not using `-i`.

## Dependencies
- Bash internals: `builtins.h`, `shell.h`, `common.h`, `bashgetopt.h`, `QUIT`.
- POSIX/libc: `open/read/write/close`, file flags, `errno`/`strerror`.

## Integration role
Provides pipeline fan-out behavior inside Bash process for scripts that want tee semantics without external command execution.

## Risks
- Large/slow outputs can block shell process due to synchronous write fan-out.
- Partial failure model: continues on some errors, but resulting outputs can diverge.
- Interrupt policy manipulates shared shell state (`interrupt_immediately`).

## Study notes
- Always includes stdout as first sink (`fd=1`) and skips closing it during cleanup.
