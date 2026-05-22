# Research: sources/arch-packaging/devtools/src/lib/auth.sh

## Purpose
Implements `pkgctl auth` command family for authentication workflows.

## Important symbols/config
- Include guard: `DEVTOOLS_INCLUDE_AUTH_SH`.
- `_DEVTOOLS_LIBRARY_DIR` defaults to `@pkgdatadir@`.
- `pkgctl_auth_usage`: documents `login` and `status`.
- `pkgctl_auth`: routes subcommands:
  - `login` -> `lib/auth/login.sh` / `pkgctl_auth_login`
  - `status` -> `lib/auth/status.sh` / `pkgctl_auth_status`

## Dependencies
- Expects shared `die` utility.
- Uses `set -e` (not `pipefail`) for strict failure on non-zero commands.

## Integration role
CLI multiplexer between core `pkgctl` and auth sub-implementations.

## Risks
- Missing/invalid module files break command at source time.
- No fallback behavior for unknown command aliases.

## Study notes
File explicitly states it can be included under either strict or non-strict shell flags.
