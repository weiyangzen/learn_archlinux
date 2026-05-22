# Research: `view.sh`

## Purpose
Implements `pkgctl issue view`, showing a detailed single-issue view in terminal or browser, with optional comment/activity listing.

## Important Symbols / Config
- `pkgctl_issue_view_usage`: command reference.
- `pkgctl_issue_view`: main routine.
- Flags: `--package`, `--comments`, `--web`.
- Reads and displays:
  - core issue fields (`iid`, `title`, `state`, `description`, author/timestamps)
  - votes, comment count, confidentiality, labels, assignees
  - closure metadata when applicable.
- Optional comments fetch with ascending chronology: `sort=asc&order_by=created_at`.

## Dependencies
- Internal libs: `lib/common.sh`, `lib/api/gitlab.sh`, `lib/util/term.sh`.
- External commands: `jq`, `glow`, `mktemp`, `xdg-open`.
- API wrappers:
  - `gitlab_project_issue`
  - `gitlab_project_issue_notes`
  - numerous label/state/color helpers.

## Integration Role
Read-only detail surface for issue inspection; complements `list.sh` by exposing full markdown body and threaded notes.

## Risks
- Contains a likely debug leftover: writes raw notes JSON to `/tmp/notes.json` when `--comments` is used.
- Assignee rendering can output an empty string without explicit placeholder when unassigned.
- Browser mode requires `xdg-open`.

## Study Notes
- Presentation includes confidentiality and resolution badges inline with state/severity/status.
- Uses spinner-based API progress feedback for comments retrieval.
