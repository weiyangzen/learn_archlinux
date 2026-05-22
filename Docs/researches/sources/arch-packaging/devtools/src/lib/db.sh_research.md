# Research: sources/arch-packaging/devtools/src/lib/db.sh

## Purpose
Implements `pkgctl db` command dispatcher for repository database operations.

## Important symbols/config
- Include guard: `DEVTOOLS_INCLUDE_DB_SH`.
- `_DEVTOOLS_LIBRARY_DIR` defaults to `@pkgdatadir@`.
- `pkgctl_db_usage`: documents `move`, `remove`, `update`.
- `pkgctl_db` routes:
  - `move` -> `lib/db/move.sh` / `pkgctl_db_move`
  - `remove` -> `lib/db/remove.sh` / `pkgctl_db_remove`
  - `update` -> `lib/db/update.sh` / `pkgctl_db_update`

## Dependencies
- Requires common `die` function and sourced subcommand scripts.
- Uses `set -e` strict mode.

## Integration role
CLI facade for pacman repo DB mutation workflows, used directly and by release flow.

## Risks
- Any sourced module failure aborts immediately.
- Option parsing is strict and rejects unknown forms without fallback.

## Study notes
Consistent design with other command families: help on empty args, immediate exit after dispatch.
