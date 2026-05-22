# Research: sources/arch-packaging/devtools/src/lib/aur.sh

## Purpose
Implements `pkgctl aur` command dispatch and help text for AUR-related operations.

## Important symbols/config
- Include guard: `DEVTOOLS_INCLUDE_AUR_SH`.
- `_DEVTOOLS_LIBRARY_DIR` defaults to `@pkgdatadir@`.
- `pkgctl_aur_usage`: usage/command reference.
- `pkgctl_aur`: option parser and subcommand router.
- Supported subcommand: `drop-from-repo` -> sources `lib/aur/drop-from-repo.sh` and runs `pkgctl_aur_drop_from_repo`.

## Dependencies
- Runtime expects `die` helper from common library.
- Uses `set -eo pipefail` for strict command failure behavior.

## Integration role
Top-level entrypoint shim that delegates actual AUR logic to submodules.

## Risks
- Single subcommand currently; unsupported words fail hard.
- Depends on sourced module path correctness at install time.

## Study notes
Dispatch updates `_DEVTOOLS_COMMAND` to keep nested help/error context accurate.
