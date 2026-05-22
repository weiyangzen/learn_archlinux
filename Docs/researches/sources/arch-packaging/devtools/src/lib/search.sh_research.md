# Research: sources/arch-packaging/devtools/src/lib/search.sh

## Purpose
Provides `pkgctl search` across Arch packaging GitLab projects with `pretty`, `plain`, and `json` output modes.

## Important symbols/config
- Include guard: `DEVTOOLS_INCLUDE_SEARCH_SH`.
- Sources core dependencies: `common.sh`, `api/gitlab.sh`, `valid-search.sh`, `util/term.sh`, and makepkg util/message libs.
- `pkgctl_search_usage`: query syntax, filters, output options.
- `pkgctl_search_check_option_group_format`: enforces mutually exclusive format flags.
- `pkgctl_search` behavior:
  - Parses options: `--no-default-filter`, `--json`, `--format`, `--no-line-number`.
  - Applies default query filter: `-path:keys/pgp/*.asc`.
  - Falls back from `pretty` to `plain` if `bat` is missing.
  - Calls `gitlab_api_search` with spinner status file under `${WORKDIR}`.
  - Resolves unique `project_id` values to names via `gitlab_lookup_project_names`.
  - `json`: injects `project_name` fields with dynamic jq program.
  - `plain`: prints `project/path` and optional colored line numbers.
  - `pretty`: uses `bat` with custom syntax mappings for PKGBUILD, install/sysusers/tmpfiles, hooks.

## Dependencies
- CLI tools: `jq`, optional `bat`, `mktemp`, `seq`.
- Shared state from `common.sh` (`WORKDIR`, colors, message helpers).
- Authenticated GitLab API wrappers from `api/gitlab.sh`.

## Integration role
Developer-facing discovery tool for cross-repo code/config inspection in the packaging namespace.

## Risks
- Requires working auth/token path; failures surface at API call stage.
- Heavy reliance on `jq` and shaped JSON fields from API wrappers.
- Uses emoji status text; terminal/font mismatches may degrade spinner output.

## Study notes
Default filter intentionally hides armored PGP key blobs to reduce irrelevant high-volume matches.
