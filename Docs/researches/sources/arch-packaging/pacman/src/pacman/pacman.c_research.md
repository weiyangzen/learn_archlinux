# Research: sources/arch-packaging/pacman/src/pacman/pacman.c

## Purpose
Main CLI frontend for pacman: parses arguments, validates option combinations, initializes runtime/config, and dispatches operation modules.

## Important Symbols
- Global target list: `pm_targets`.
- CLI parsing and validation pipeline:
  - `parsearg_op`, `parsearg_global`, per-op parsers (`parsearg_query`, `parsearg_sync`, etc.)
  - per-op conflict validators (`checkargs_*`)
  - two-pass parse strategy in `parseargs`.
- UX helpers: `usage`, `version`, `options_cmp` for sorted help output.
- Runtime setup: `localize`, `setuseragent`, `cleanup`, `cl_to_log`.
- Entry point: `main` dispatching to `pacman_database`, `pacman_query`, `pacman_sync`, `pacman_remove`, `pacman_upgrade`, `pacman_deptest`, `pacman_files`.

## Dependencies
- `conf.c` for config+libalpm setup.
- `sighandler.c` for segv/winch/interrupt behavior.
- Operation modules via `pacman.h`.
- `util.*` for path, prompt, terminal, printing, and root-need checks.

## Integration Role
- Top-level orchestrator controlling precedence: CLI options -> config file -> compiled defaults.
- Ensures operation and global flags are coherent before touching databases.

## Risks
- Large option matrix with many incompatible combinations; validation drift can cause unsafe or confusing invocations.
- Stdin target ingestion (`-`) and reopen logic is subtle and terminal-context dependent.

## Study Notes
- `print` mode force-enables noninteractive/no-lock/no-conflict flags for dry output plans.
