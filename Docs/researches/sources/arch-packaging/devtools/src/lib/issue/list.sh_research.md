# Research: `list.sh`

## Purpose
Implements `pkgctl issue list`, providing filtered issue listing for one or more packaging projects or for the whole packaging subgroup, with terminal-table and browser output modes.

## Important Symbols / Config
- `pkgctl_issue_list_usage`: CLI reference.
- `pkgctl_issue_list`: argument parsing, query construction, per-project/group execution.
- `print_issue_list`: post-processing and table rendering.
- Key flags:
  - scope selectors: `--group`, `--assigned-to-me`, `--created-by-me`
  - state/filter: `--all`, `--closed`, `--label`, `--priority`, `--resolution`, `--scope`, `--severity`, `--status`
  - search: `--search`, `--in`
  - identity filters: `--assignee`, `--author`, `--confidentiality`
  - output: `--web`.
- Builds API query parameters (`params`) and separate web query params (`web_params`).

## Dependencies
- Internal libs: `lib/common.sh`, `lib/api/gitlab.sh`, `lib/util/term.sh`.
- External commands/tools: `jq`, `mktemp`, `gum table`, `xdg-open`.
- API wrappers/helpers:
  - `gitlab_projects_issues_list`, `gitlab_group_issue_list`
  - `gitlab_lookup_project_names`, `gitlab_api_get_user`
  - label/state mapping and color helpers.

## Integration Role
Primary read/reporting surface for issue triage. It aggregates results, enriches with project-name lookups, and renders concise severity/status/scope aging views used by maintainers.

## Risks
- Strong terminal-tool dependency (`gum`, spinner helpers); missing tools degrade UX or break output.
- Uses dynamic scoping from parent function variables (`group`, `separator`) inside `print_issue_list`, which is fragile if refactored.
- Rendering width math uses `COLUMNS`; narrow terminals can produce heavy title truncation.

## Study Notes
- Supports both project list and group-level queries in one command path.
- Includes confidentiality icon marker and per-field color-coded status presentation.
