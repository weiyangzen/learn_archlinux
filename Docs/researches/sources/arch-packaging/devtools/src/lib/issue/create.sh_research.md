# Research: `create.sh`

## Purpose
Implements `pkgctl issue create`, including templated issue drafting, label assignment, confidentiality setting, browser handoff, and recovery-file support for interrupted runs.

## Important Symbols / Config
- `pkgctl_issue_create_usage`: full CLI contract.
- `pkgctl_issue_create`: main flow.
- `pkgctl_issue_write_recovery_file`: persistence for failed/interrupted edits.
- Flags: `--package`, `--title`, `--file`, `--edit`, `--web`, `--recover`, plus label/confidentiality selectors.
- `issue_template_url`: default template source in Arch packaging templates repo.
- Recovery location: `${XDG_DATA_HOME:-$HOME/.local/share}/devtools/recovery/issue_create_<pkgbase>.md`.

## Dependencies
- Internal libs: `lib/common.sh`, `lib/api/gitlab.sh`, `lib/util/term.sh`.
- External commands: `curl`, `mktemp`, `jq`, `xdg-open`, `head`, `tail`, `rm`.
- API wrappers/helpers:
  - `gitlab_project_name_to_path`
  - `gitlab_project_issue_create`
  - label mappers (`priority_as_gitlab_label`, etc.)

## Integration Role
Primary issue-ingress module for the packaging workflow. It standardizes issue creation metadata and provides resiliency via recoverable draft files.

## Risks
- Depends on remote template fetch (`curl`); template outages block non-`--file` creation.
- Title parsing relies on `# Title: ...` convention and placeholder rejection (`PLACEHOLDER`), which can be bypassed by malformed files.
- Recovery file may contain sensitive draft content on local disk until cleanup.

## Study Notes
- The `--web` path bypasses local validation and delegates to GitLab UI.
- Recovery overwrite prompts reduce accidental loss but add interactive branching complexity.
