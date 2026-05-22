# Research: sources/arch-packaging/devtools/src/lib/api/archweb.sh

## Purpose
Provides small Archweb API helpers to fetch package-base lists, either globally or filtered by maintainer.

## Important symbols/config
- Include guard: `DEVTOOLS_INCLUDE_API_ARCHWEB_SH`.
- Shared lib bootstrap: `_DEVTOOLS_LIBRARY_DIR` fallback to `@pkgdatadir@`, then `source .../lib/common.sh`.
- Shell safety: `set -e` and `set -o pipefail`.
- `archweb_query_all_packages()`:
  - Ensures `WORKDIR` via `setup_workdir`.
  - Calls `curl` against `PKGBASE_MAINTAINER_URL` and extracts top-level keys with `jq 'keys[]'`.
  - Uses `stat_busy/stat_done/stat_failed` and `print_workdir_error` for user-visible status and diagnostics.
- `archweb_query_maintainer_packages maintainer`:
  - Same API source, filters keys where maintainer appears in package maintainer list.
  - `jq` expression uses parent object + `index()` membership test.

## Dependencies
- Internal functions/vars from `common.sh`: `setup_workdir`, `stat_busy`, `stat_done`, `stat_failed`, `print_workdir_error`, `WORKDIR`.
- Runtime tools: `curl`, `jq`, `mapfile`, `wait`.
- External config variable: `PKGBASE_MAINTAINER_URL`.

## Integration role
Acts as a low-level data source adapter for higher-level devtools workflows that need authoritative package-base enumerations before operating on repos/issues.

## Risks
- Hard dependency on network endpoint shape (`keys[]` top-level object); API schema drift breaks both functions.
- Error capture funnels `curl` and `jq` stderr into one file, which can hide which stage failed first.
- Maintainer filtering is exact substring-style `index()` matching; ambiguous maintainer names could overmatch if naming conventions change.

## Study notes
- Both helpers print one pkgbase per line, making them composable in shell pipelines.
- Process-substitution + `wait $!` is used to fail fast on either `curl` or `jq` errors while still using `mapfile` ergonomics.
