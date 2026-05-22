# Research: `comment.sh`

## Purpose
Implements `pkgctl issue comment` (alias `note` via dispatcher), adding a note to an existing issue.

## Important Symbols / Config
- `pkgctl_issue_comment_usage`: help text.
- `pkgctl_issue_comment`: core function.
- Flags: `--package`, `--message`, `--edit`.
- If no `--message` is provided, it forces editor input.
- Default pkgbase source is current dir with `PKGBUILD`.

## Dependencies
- Internal libs: `lib/common.sh`, `lib/api/gitlab.sh`.
- External commands: `mktemp`, `jq`, `glow`, `realpath`, `basename`.
- API wrapper: `gitlab_create_project_issue_note`.

## Integration Role
Lightweight write-path module for ongoing issue discussion; used by workflows that need supplemental context without changing issue state.

## Risks
- No explicit empty-message validation after editor exit; blank comments rely on GitLab/API-side validation.
- `glow` is required for markdown rendering of the resulting note.
- Uses sourced shell context; undeclared temporaries (e.g., `msgfile`) may leak globally.

## Study Notes
- Very small surface area compared with create/edit/list; good entry point for tracing note API behavior.
- Output focuses on created note metadata (`created_at`, `author`, `body`).
