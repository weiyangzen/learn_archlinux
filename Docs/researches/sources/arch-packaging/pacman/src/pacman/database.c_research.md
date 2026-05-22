# Research: sources/arch-packaging/pacman/src/pacman/database.c

## Purpose
Implements `pacman -D` operations: install-reason mutation and database consistency checks for local and sync DBs.

## Important Symbols
- Entry point: `pacman_database`.
- Install reason update flow: `change_install_reason` (`--asdeps`, `--asexplicit`).
- Local DB integrity helpers:
  - `check_db_local_files`
  - `check_db_missing_deps`
  - `check_db_local_package_conflicts`
  - `check_db_local_filelist_conflicts` (collect/sort/compare file ownership)
- Sync DB consistency: `check_db_sync`.

## Dependencies
- libalpm DB/package APIs for caches, dependency/conflict checks, and reason mutation.
- Transaction init/release utilities for locked DB mutation.

## Integration Role
- Dispatch target for `PM_OP_DATABASE` in `pacman.c`.
- Shares transaction and error-reporting conventions with other operation modules.

## Risks
- File conflict scan allocates and sorts potentially large in-memory arrays for big package sets.
- Local directory/file checks are filesystem-sensitive and can report many errors on partially corrupted DBs.

## Study Notes
- `-Dk` checks local DB; `-Dkk` aggregates sync DBs and checks dependencies there.
