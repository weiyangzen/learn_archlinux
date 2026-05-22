# Research: sources/arch-packaging/pacman/src/pacman/pacman.h

## Purpose
Declares operation entry points for pacman command modules and shared caller prefix constant.

## Important Symbols
- `PACMAN_CALLER_PREFIX` for log action tagging.
- Operation functions:
  - `pacman_database`, `pacman_deptest`, `pacman_files`, `pacman_query`, `pacman_remove`, `pacman_sync`, `pacman_upgrade`
  - `sync_prepare_execute` exposed for reuse by upgrade path.

## Dependencies
- `alpm_list_t` targets in function signatures.

## Integration Role
- Central dispatch contract consumed by `pacman.c`.

## Risks
- Exporting `sync_prepare_execute` couples upgrade flow to sync transaction-finalization behavior.

## Study Notes
- Header captures architecture where each high-level operation is isolated in its own translation unit.
