# Research: sources/base-system/bash/examples/loadables/mkdir.c

## Purpose
`mkdir` builtin with optional parent creation (`-p`) and mode specification (`-m`).

## Important Symbols/Config
- Parses symbolic/octal modes via `parse_symbolic_mode`/`read_octal`.
- `make_path` creates intermediate directories, adjusting modes and respecting original umask.
- Computes parent mode with owner write/search permissions.

## Dependencies
- Filesystem syscalls (`mkdir`, `chmod`, `stat`, `umask`), Bash mode parser utilities.

## Integration Role
Internal directory creation primitive comparable to external `mkdir`.

## Risks
- In-place path mutation and repeated stat/mkdir introduces race opportunities.
- Error messaging references shell quotes/backticks inconsistently.

## Study Notes
Detailed example of path-component iteration and umask-aware mode logic.
