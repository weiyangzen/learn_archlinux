# Research: sources/base-system/bash/lib/readline/shell.c

## Purpose
Standalone implementations of shell-like utility functions Readline expects when not relying on bash-provided versions.

## Important Symbols / Config
- `sh_single_quote`: shell-safe single-quote escaping.
- `sh_set_lines_and_columns`: updates environment `LINES`/`COLUMNS` via `setenv` or `putenv`.
- `sh_get_env_value`, `sh_get_home_dir`, `sh_unset_nodelay_mode`.
- Utility macros for integer buffer sizing (`INT_STRLEN_BOUND`).

## Dependencies
- Standard libc/unistd/fcntl/pwd APIs, plus `rldefs.h`, `rlshell.h`, `xmalloc.h`.

## Integration Role
Supplies env/home/quoting and fd-flag helpers used by initialization, completion, and tty/input layers.

## Risks
- `putenv` branch uses static buffers, so repeated updates overwrite previous env-string storage as expected but non-thread-safe.
- `sh_get_home_dir` caches first resolved value.

## Study Notes
- Designed to be replaced/resolved by bash symbols when linked inside bash.
