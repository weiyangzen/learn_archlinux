# Research: sources/arch-packaging/devtools/src/lib/license.sh

## Purpose
Implements `pkgctl license` command family to check/setup package license compliance tooling.

## Important symbols/config
- Include guard: `DEVTOOLS_INCLUDE_LICENSE_SH`.
- `_DEVTOOLS_LIBRARY_DIR` defaults to `@pkgdatadir@`.
- `pkgctl_license_usage`: describes `check` and `setup`.
- `pkgctl_license` routes:
  - `check` -> `lib/license/check.sh` / `pkgctl_license_check` (propagates exit code)
  - `setup` -> `lib/license/setup.sh` / `pkgctl_license_setup`

## Dependencies
- Expects shared `die` helper and installed submodules.
- Uses `set -e`.

## Integration role
Thin command router around deeper REUSE/license auditing modules.

## Risks
- Default case treats any unknown token as invalid argument (no suggestion output).
- Strong reliance on packaging-time path substitution.

## Study notes
Mirrors `version.sh` pattern with subcommands and delegated implementations.
