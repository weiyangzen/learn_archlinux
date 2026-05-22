# Research: sources/arch-packaging/devtools/src/lib/db/update.sh

## Purpose
Defines `pkgctl_db_update`, a minimal command that triggers final binary-repository database update on the release host.

## Important Symbols and Config
- `DEVTOOLS_INCLUDE_DB_UPDATE_SH`: include guard.
- `_DEVTOOLS_LIBRARY_DIR`: source root for shared library imports.
- `pkgctl_db_update_usage()`: command help.
- `pkgctl_db_update()`: rejects all arguments except `--help`, then runs remote `db-update`.
- `PACKAGING_REPO_RELEASE_HOST`: SSH destination for the release action.

## Dependencies
- `lib/common.sh` for shared error function `die`.
- External SSH access and server-side `db-update` command.

## Integration Role
Represents the finalization step after package transfer/staging, delegating actual repository index regeneration/update to central release infrastructure.

## Risks and Edge Cases
- Any unexpected argument is treated as fatal (`die`), so wrappers/callers must pass clean input.
- Full reliance on remote endpoint health and permissions.
- No dry-run mode; execution is immediate once invoked.

## Study Notes
- Similar pattern to `move.sh`: strict parsing plus remote dispatch.
- Intentionally narrow interface reduces local complexity and keeps release authority centralized.
