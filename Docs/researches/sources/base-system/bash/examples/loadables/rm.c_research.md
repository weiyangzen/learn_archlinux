# Research: sources/base-system/bash/examples/loadables/rm.c

## Purpose
Implements a loadable `rm` builtin for Bash with support for file removal and recursive directory deletion (`-r`/`-R`), plus force mode (`-f`).

## Important symbols/config
- `rm_builtin(WORD_LIST *list)`: option parsing and main dispatch.
- `rm_file(const char *fname)`: unlink-first removal flow; may recurse into directories.
- `_remove_directory(const char *dirname)`: scans directory entries and removes children recursively.
- Global flags: `static int force, recursive`.
- Options: `-r`, `-R`, `-f`; `-i` returns `EX_DISKFALLBACK` (delegate to disk command behavior).
- Uses `QUIT` checks to stay interruptible during long removals.

## Dependencies
- Bash internals: `builtins.h`, `shell.h`, `common.h`, `bashgetopt.h`.
- POSIX/libc: `opendir/readdir/closedir`, `unlink`, `rmdir`, `errno`, `strerror`.
- Bash helper `file_isdir()` to disambiguate unlink errors for directories.

## Integration role
Provides an in-process `rm` path for scripts/shell sessions when enabled as a loadable builtin, including recursive delete behavior normally provided by external coreutils.

## Risks
- Recursive deletion is destructive and runs in shell process context.
- `-f` suppresses many errors, reducing observability.
- Directory traversal + deletion race windows remain (TOCTOU around entry stat/remove behavior).

## Study notes
- GNU C VLA path buffer is used under `__GNUC__`; non-GNU path falls back to `xmalloc`/`free`.
- `-i` is intentionally not implemented here and defers externally via fallback exit code.
