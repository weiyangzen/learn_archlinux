# Research: sources/base-system/bash/lib/readline/rlshell.h

## Purpose
Declares shell-utility functions that Readline expects when standalone (or imports from bash when linked inside bash).

## Important Symbols / Config
- `sh_single_quote`, `sh_set_lines_and_columns`, `sh_get_env_value`, `sh_get_home_dir`, `sh_unset_nodelay_mode`.

## Dependencies
- Includes `rlstdc.h` only.

## Integration Role
Provides narrow abstraction for environment/home/quoting/tty-flag support used across readline modules.

## Risks
- If alternative implementations diverge from expected semantics, initialization and completion behavior can drift.

## Study Notes
- `shell.c` is the default standalone implementation behind these declarations.
