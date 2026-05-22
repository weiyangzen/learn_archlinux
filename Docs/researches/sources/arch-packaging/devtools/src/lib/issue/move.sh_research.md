# Research: `move.sh`

## Purpose
Implements `pkgctl issue move`, transferring an issue from one packaging project to another, optionally adding a move rationale comment before transfer.

## Important Symbols / Config
- `pkgctl_issue_move_usage`: command docs.
- `pkgctl_issue_move`: main pipeline.
- Flags: `--package`, `--message`, `--edit`.
- Positional arguments: `<iid> <destination_package>`.
- Destination resolution: fetch destination project metadata, then extract `id` for move API.

## Dependencies
- Internal libs: `lib/common.sh`, `lib/cache.sh`, `lib/api/gitlab.sh`.
- External commands: `jq`, `mktemp`, `basename`, `realpath`.
- API wrappers:
  - `gitlab_project` (target lookup)
  - `gitlab_create_project_issue_note` (optional pre-move comment)
  - `gitlab_project_issue_move` (transfer operation)

## Integration Role
Cross-project issue-routing tool for correcting package ownership boundaries during triage.

## Risks
- Requires destination project lookup success; failures stop the move entirely.
- `lib/cache.sh` is sourced but not directly referenced here; hidden coupling/side effects may exist.
- As with similar modules, editor temp variable usage is not consistently `local`.

## Study Notes
- Returns a new IID in the destination project and prints the canonical moved issue URL.
- Uses basename normalization for both source and destination package inputs.
