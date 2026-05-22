# Research: sources/arch-packaging/devtools/src/lib/repo.sh

## Purpose
Implements `pkgctl repo` command dispatch for packaging repository lifecycle operations.

## Important symbols/config
- Include guard: `DEVTOOLS_INCLUDE_REPO_SH`.
- `_DEVTOOLS_LIBRARY_DIR` defaults to `@pkgdatadir@`.
- `pkgctl_repo_usage`: documents subcommands and examples.
- `pkgctl_repo` routes to modules:
  - `clean` -> `lib/repo/clean.sh`
  - `clone` -> `lib/repo/clone.sh`
  - `configure` -> `lib/repo/configure.sh`
  - `create` -> `lib/repo/create.sh`
  - `switch` -> `lib/repo/switch.sh`
  - `web` -> `lib/repo/web.sh`

## Dependencies
- Shared `die` helper.
- Sourced subcommand implementations in packaged library path.

## Integration role
Top-level command multiplexer for day-to-day packaging repo management.

## Risks
- Runtime success depends on all routed scripts being present and compatible.
- Strict parser rejects unknown short forms/extensions.

## Study notes
The command updates `_DEVTOOLS_COMMAND` before dispatch to keep nested usage messages contextual.
