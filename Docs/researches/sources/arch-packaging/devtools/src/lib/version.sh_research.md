# Research: sources/arch-packaging/devtools/src/lib/version.sh

## Purpose
Implements `pkgctl version` command dispatch for upstream version checking and upgrade/setup flows.

## Important symbols/config
- Include guard: `DEVTOOLS_INCLUDE_VERSION_SH`.
- `_DEVTOOLS_LIBRARY_DIR` defaults to `@pkgdatadir@`.
- `pkgctl_version_usage`: documents `check`, `setup`, `upgrade`.
- `pkgctl_version` routes:
  - `check` -> `lib/version/check.sh` / `pkgctl_version_check` (propagates exit status)
  - `upgrade` -> `lib/version/upgrade.sh` / `pkgctl_version_upgrade` (propagates exit status)
  - `setup` -> `lib/version/setup.sh` / `pkgctl_version_setup`

## Dependencies
- Shared `die` helper and subcommand modules.
- Uses `set -e` strict error mode.

## Integration role
Entrypoint facade for nvchecker-assisted version management lifecycle.

## Risks
- Any failure in sourced subcommand scripts aborts command.
- Invalid tokens are always handled as hard errors.

## Study notes
Pattern is parallel to `license.sh`, reinforcing a uniform command-family structure across devtools.
