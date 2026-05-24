# Folder Research: sources/arch-packaging/aurweb/templates/pkgbase

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 9
- Recursive files: 10
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/aurweb/templates/pkgbase/comments`

## Direct File Signals

### `sources/arch-packaging/aurweb/templates/pkgbase/comaintainers.html`

- Status: `OK`
- Renders the package-base co-maintainer management page. It provides a single textarea-based editor for the owner to maintain the co-maintainer username list in bulk (one username per line).
- - `errors`: optional list rendered as translated error messages.

### `sources/arch-packaging/aurweb/templates/pkgbase/delete.html`

- Status: `OK`
- Implements the irreversible package-base deletion confirmation page. It informs the operator which packages will be deleted and requires explicit confirmation before submit.
- - `errors`: translated validation/authorization failures.

### `sources/arch-packaging/aurweb/templates/pkgbase/disown.html`

- Status: `OK`
- Renders disown workflow for a package base. It supports both self-disown (maintainer/co-maintainer path) and moderator-style disown (non-maintainer path with closure-comment behavior).
- - `is_maint`, `is_comaint`: branch UI behavior.

### `sources/arch-packaging/aurweb/templates/pkgbase/flag-comment.html`

- Status: `OK`
- Displays the full reason/comment attached to an out-of-date flag for a pkgbase, including who flagged it and when.
- - `pkgbase.FlaggerComment`: main quoted content.

### `sources/arch-packaging/aurweb/templates/pkgbase/flag.html`

- Status: `OK`
- Provides the form to flag a pkgbase as out-of-date, with guidance to avoid misuse (bug reports, VCS package version misunderstandings).
- - `pkgbase.packages.all()`: lists affected package names.

### `sources/arch-packaging/aurweb/templates/pkgbase/index.html`

- Status: `OK`
- Composes the main package-base detail page by stitching together reusable partials for search, actions, metadata, details, and comments.
- - Includes:

### `sources/arch-packaging/aurweb/templates/pkgbase/merge.html`

- Status: `OK`
- Implements irreversible pkgbase merge UI: merge current base into target base, delete current package set, and close related requests.
- - `errors`: translated validation errors.

### `sources/arch-packaging/aurweb/templates/pkgbase/request.html`

- Status: `OK`
- Renders the package request submission page for three workflows: `deletion`, `merge`, and `orphan`. It captures structured request type plus rationale comments.
- - `type` drives selected `<option>` and dynamic hints.

### `sources/arch-packaging/aurweb/templates/pkgbase/voters.html`

- Status: `OK`
- Shows the list of users who voted for a pkgbase and the timestamp of each vote.
- - `pkgbase.Name`: used for heading and backlink to package details.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
