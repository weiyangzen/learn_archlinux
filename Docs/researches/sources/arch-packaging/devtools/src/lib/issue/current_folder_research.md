# Folder Research: sources/arch-packaging/devtools/src/lib/issue

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 9
- Recursive files: 9
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/src/lib/issue/close.sh`

- Status: `OK`
- Implements `pkgctl issue close`, closing an existing GitLab issue for an Arch packaging project. It can optionally add a comment and a resolution label while closing.
- - `pkgctl_issue_close_usage`: CLI help/contract.

### `sources/arch-packaging/devtools/src/lib/issue/comment.sh`

- Status: `OK`
- Implements `pkgctl issue comment` (alias `note` via dispatcher), adding a note to an existing issue.
- - `pkgctl_issue_comment_usage`: help text.

### `sources/arch-packaging/devtools/src/lib/issue/create.sh`

- Status: `OK`
- Implements `pkgctl issue create`, including templated issue drafting, label assignment, confidentiality setting, browser handoff, and recovery-file support for interrupted runs.
- - `pkgctl_issue_create_usage`: full CLI contract.

### `sources/arch-packaging/devtools/src/lib/issue/edit.sh`

- Status: `OK`
- Implements `pkgctl issue edit`/`update`, enabling updates to title, description, confidentiality, and labels on an existing issue, with optional editor-based full-text editing and recovery.
- - `pkgctl_issue_edit_usage`: command reference.

### `sources/arch-packaging/devtools/src/lib/issue/issue.sh`

- Status: `OK`
- Top-level dispatcher for `pkgctl issue` subcommands. It validates command selection and sources the matching module lazily.
- - `pkgctl_issue_usage`: documents supported subcommands.

### `sources/arch-packaging/devtools/src/lib/issue/list.sh`

- Status: `OK`
- Implements `pkgctl issue list`, providing filtered issue listing for one or more packaging projects or for the whole packaging subgroup, with terminal-table and browser output modes.
- - `pkgctl_issue_list_usage`: CLI reference.

### `sources/arch-packaging/devtools/src/lib/issue/move.sh`

- Status: `OK`
- Implements `pkgctl issue move`, transferring an issue from one packaging project to another, optionally adding a move rationale comment before transfer.
- - `pkgctl_issue_move_usage`: command docs.

### `sources/arch-packaging/devtools/src/lib/issue/reopen.sh`

- Status: `OK`
- Implements `pkgctl issue reopen`, reopening a closed issue and optionally attaching a comment explaining why.
- - `pkgctl_issue_reopen_usage`: help text.

### `sources/arch-packaging/devtools/src/lib/issue/view.sh`

- Status: `OK`
- Implements `pkgctl issue view`, showing a detailed single-issue view in terminal or browser, with optional comment/activity listing.
- - `pkgctl_issue_view_usage`: command reference.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
