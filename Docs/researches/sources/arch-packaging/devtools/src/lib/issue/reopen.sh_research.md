# Research: `reopen.sh`

## Purpose
Implements `pkgctl issue reopen`, reopening a closed issue and optionally attaching a comment explaining why.

## Important Symbols / Config
- `pkgctl_issue_reopen_usage`: help text.
- `pkgctl_issue_reopen`: main function.
- Flags: `--package`, `--message`, `--edit`.
- Core state action: `params="state_event=reopen"`.
- Additional behavior: if a resolution label exists, it is removed on reopen (`remove_labels=<resolution-label>`).

## Dependencies
- Internal libs: `lib/common.sh`, `lib/api/gitlab.sh`.
- External commands: `jq`, `mktemp`, `realpath`, `basename`, `glow`.
- API wrappers:
  - `gitlab_project_issue` (fetch current labels)
  - `gitlab_create_project_issue_note`
  - `gitlab_project_issue_edit`.

## Integration Role
State-reversal counterpart to `close.sh`, restoring active issue status while cleaning closure-specific metadata (resolution label).

## Risks
- Assumes a single resolution label semantics; unusual label combinations may not be fully normalized.
- Markdown rendering depends on `glow` availability.
- Similar temporary variable scoping caveat (`msgfile` not `local`).

## Study Notes
- Good example of pre-mutation read (`gitlab_project_issue`) to compute mutation params.
- Final output mirrors close/view formatting for triage continuity.
