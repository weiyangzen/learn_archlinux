# Research: `close.sh`

## Purpose
Implements `pkgctl issue close`, closing an existing GitLab issue for an Arch packaging project. It can optionally add a comment and a resolution label while closing.

## Important Symbols / Config
- `pkgctl_issue_close_usage`: CLI help/contract.
- `pkgctl_issue_close`: main flow.
- Flags: `--package`, `--message`, `--edit`, `--resolution`.
- `params="state_event=close"` plus optional `add_labels=<resolution-label>`.
- Default pkgbase resolution: current directory must contain `PKGBUILD` if `--package` is omitted.
- Uses environment editors: `VISUAL` then `EDITOR`.

## Dependencies
- Internal libs: `lib/common.sh`, `lib/api/gitlab.sh`.
- External commands: `jq`, `mktemp`, `realpath`, `basename`, `glow`.
- GitLab API wrappers:
  - `gitlab_create_project_issue_note`
  - `gitlab_project_issue_edit`
  - label/state formatting helpers (`gitlab_*_from_labels`, colors, display).

## Integration Role
This is a state-transition action module called by `issue.sh` dispatcher (`pkgctl_issue close ...`). It performs write operations against GitLab and then renders a formatted summary of the updated issue, plus the added note when provided.

## Risks
- If `glow` is unavailable, comment rendering may fail at display time.
- `msgfile` is not declared `local`, so variable leakage to caller scope is possible in sourced-shell usage.
- Assumes GitLab response fields are present; malformed API responses can break `jq` extraction.

## Study Notes
- UX pattern matches other issue subcommands: parse args, resolve pkgbase, optional editor, API call, pretty print.
- Resolution handling is additive (`add_labels`) rather than replacing all labels.
