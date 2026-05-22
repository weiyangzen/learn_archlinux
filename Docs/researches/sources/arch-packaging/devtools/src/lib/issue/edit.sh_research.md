# Research: `edit.sh`

## Purpose
Implements `pkgctl issue edit`/`update`, enabling updates to title, description, confidentiality, and labels on an existing issue, with optional editor-based full-text editing and recovery.

## Important Symbols / Config
- `pkgctl_issue_edit_usage`: command reference.
- `pkgctl_issue_edit`: primary edit pipeline.
- `pkgctl_issue_write_recovery_file`: stores unsaved edits.
- Flags: `--package`, `--title`, `--edit`, `--recover`, and label/confidentiality selectors.
- Recovery location: `${XDG_DATA_HOME:-$HOME/.local/share}/devtools/recovery/issue_edit_<pkgbase>.md`.
- Change-set assembly via incremental JSON merge:
  - starts from `data='{}'`
  - merges conditional `jq --null-input` fragments.

## Dependencies
- Internal libs: `lib/common.sh`, `lib/api/gitlab.sh`, `lib/util/term.sh`.
- External commands: `jq`, `mktemp`, `head`, `tail`, `rm`, editors via `VISUAL`/`EDITOR`.
- API wrappers:
  - `gitlab_project_issue` (read current state)
  - `gitlab_project_issue_edit` (apply updates)

## Integration Role
Mutation module for issue maintenance after creation; used by maintainers/wranglers to keep metadata and content synchronized with ongoing triage.

## Risks
- Call site uses `gitlab_project_issue_edit "${pkgbase}" "${iid}" "${params}" "${data}"` while `params` is never defined in this function, creating ambiguity about intended API invocation.
- Confidentiality is sent through `jq --arg confidential ...`, which produces a string (`"true"`/`"false"`) rather than JSON boolean unless API layer converts it.
- Recovery file for edits can retain stale or sensitive issue text if not removed.

## Study Notes
- The function tries to avoid no-op writes by diffing against current title/description/confidentiality before constructing payload.
- Reuses the same `# Title:` front-matter convention as create.
