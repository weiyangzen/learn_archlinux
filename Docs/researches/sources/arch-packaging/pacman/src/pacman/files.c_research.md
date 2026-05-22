# Research: sources/arch-packaging/pacman/src/pacman/files.c

## Purpose
Implements `pacman -F` file database operations: sync files DB refresh, file ownership lookup, package file listing, regex and machine-readable modes.

## Important Symbols
- Entry point: `pacman_files`.
- Search/list engines:
  - `files_search` with `struct filetarget` and optional regex compilation.
  - `files_list` for package-targeted listing.
- Output helpers:
  - `print_line_machinereadable`, `dump_pkg_machinereadable`
  - `print_owned_by`, `print_match`, `dump_file_list`
- Mode flags consumed from config: `op_q_list`, `op_s_sync`, `op_f_regex`, `op_f_machinereadable`, `quiet`.

## Dependencies
- libalpm sync DB package/filelist APIs and local DB for installed-state overlays.
- regex API (`regcomp`, `regexec`, `regfree`).
- Shared package formatting functions (`print_groups`, `print_installed`).

## Integration Role
- Dispatch target for `PM_OP_FILES`.
- Integrates with common sync-db refresh utility (`sync_syncdbs`) before file operations.

## Risks
- Search loops can be expensive: nested traversal over repos/packages/files.
- Regex mode compiles user patterns and may fail fast on invalid expressions.

## Study Notes
- Machine-readable mode outputs NUL-separated fields plus newline per file record.
