# Research: sources/base-system/bash/examples/loadables/sync.c

## Purpose
Implements a loadable `sync` builtin that either calls global `sync()` or `fsync()` on each provided file.

## Important symbols/config
- `sync_builtin(WORD_LIST *list)`: no args => `sync()`, args => per-file `open` + `fsync`.
- File open strategy: try `O_WRONLY`, then fallback `O_RDONLY` before syncing.
- Returns failure if any file open/fsync fails.

## Dependencies
- Bash internals: `builtins.h`, `shell.h`, `common.h`, `bashgetopt.h`, `file_error`.
- POSIX/libc: `sync`, `fsync`, `open`, `close`, `errno`.

## Integration role
Allows script-level flush semantics from within Bash without external utilities.

## Risks
- Global `sync()` can be expensive and impact system performance.
- File-level sync behavior depends on filesystem and kernel semantics.

## Study notes
- Accepts filenames as positional args only; no advanced option set.
