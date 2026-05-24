# Folder Research: sources/arch-packaging/aurweb/templates/partials/account

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/templates/partials/account/comment.html`

- Status: `OK`
- Renders one account-comment entry header and body for package comments, including deleted/edited state handling and permission-aware visibility.
- - `comment`: primary record object with fields used here: `ID`, `CommentTS`, `DelTS`, `PackageBase.Name`, `Deleter`, `Editor`, `EditedTS`.

### `sources/arch-packaging/aurweb/templates/partials/account/results.html`

- Status: `OK`
- Renders account search/listing results as a user table plus previous/next pagination controls that preserve current search parameters.
- - `users`: iterable of user records rendered into rows.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
