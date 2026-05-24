# Folder Research: sources/arch-packaging/aurweb/aurweb/scripts

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 12
- Recursive files: 12
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/aurweb/scripts/__init__.py`

- Status: `OK`
- Empty package initializer for `aurweb.scripts`. It marks the directory as a Python package and allows `from aurweb.scripts import ...` imports.
- - No symbols, constants, or executable logic.

### `sources/arch-packaging/aurweb/aurweb/scripts/adduser.py`

- Status: `OK`
- CLI utility to create a user row in aurweb DB, optionally with SSH public key metadata.
- - `parse_args()`: requires `--username`, `--email`, `--password`; optional profile fields and `--type` account type.

### `sources/arch-packaging/aurweb/aurweb/scripts/aurblup.py`

- Status: `OK`
- Synchronizes official package/provider data from configured ALPM sync DBs into `OfficialProvider` table and builds blacklist/provider mapping.
- - `_main(force=False)`: pulls repo metadata via `pyalpm`, computes:

### `sources/arch-packaging/aurweb/aurweb/scripts/config.py`

- Status: `OK`
- Command-line wrapper around aurweb configuration getters/setters/unsetters.
- - Actions: `get`, `set`, `unset`.

### `sources/arch-packaging/aurweb/aurweb/scripts/git_archive.py`

- Status: `OK`
- Runs an archive “spec” generator, writes generated files into Git repositories, and commits changes when diffs are detected.
- - Constants:

### `sources/arch-packaging/aurweb/aurweb/scripts/mkpkglists.py`

- Status: `OK`
- Builds and refreshes AUR package archive outputs (`packages.gz`, JSON metadata, pkgbase/user lists) plus SHA256 sidecar files.
- - `TYPE_MAP`: maps dependency/relation type names to RPC-style field names.

### `sources/arch-packaging/aurweb/aurweb/scripts/notify.py`

- Status: `OK`
- Comprehensive notification framework and CLI dispatcher for AUR events: password reset/welcome, comments, updates, flags, ownership/comaintainer changes, package deletion/merge, request open/close, and vote reminders.
- - Base class `Notification`:

### `sources/arch-packaging/aurweb/aurweb/scripts/pkgmaint.py`

- Status: `OK`
- Former cleanup task for stale/reserved package bases; currently intentionally disabled.
- - `_main()` (inactive in current flow): deletes `PackageBase` rows older than one day where `PackagerUID` is `NULL`.

### `sources/arch-packaging/aurweb/aurweb/scripts/popupdate.py`

- Status: `OK`
- Updates `PackageBase` vote counts and popularity scores, either globally (interval-based) or for specified package bases.
- - `run_variable(pkgbases=[])`:

### `sources/arch-packaging/aurweb/aurweb/scripts/rendercomment.py`

- Status: `OK`
- Renders package comments from markdown-like input to sanitized HTML and stores result in `PackageComment.RenderedComment`.
- - Custom markdown extensions/processors:

### `sources/arch-packaging/aurweb/aurweb/scripts/usermaint.py`

- Status: `OK`
- Privacy/maintenance task that clears stale login IP address fields for inactive users.
- - `_main()`:

### `sources/arch-packaging/aurweb/aurweb/scripts/votereminder.py`

- Status: `OK`
- Finds active proposal votes ending within a configured time window and sends reminder notifications.
- - `main()`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
