# Folder Research: sources/arch-packaging/aurweb/aurweb/pkgbase

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/aurweb/pkgbase/__init__.py`

- Status: `OK`
- Empty package marker for the `aurweb.pkgbase` module namespace. It enables imports such as `from aurweb.pkgbase import util` used by sibling modules.
- - No runtime symbols are defined.

### `sources/arch-packaging/aurweb/aurweb/pkgbase/actions.py`

- Status: `OK`
- Implements state-changing package-base operations for AUR web requests: notify/unnotify, unflag, disown, adopt, delete, and merge. The module combines permission-aware orchestration, transactional DB mutation, request...
- - `pkgbase_notify_instance` / `pkgbase_unnotify_instance`: subscribe or remove current user notification rows.

### `sources/arch-packaging/aurweb/aurweb/pkgbase/util.py`

- Status: `OK`
- Provides shared pkgbase utilities for view-context assembly and comaintainer lifecycle management (add/remove/priority rotation), including notification creation and dispatch helpers.
- - `make_context(request, pkgbase, context=None)`: builds template context with:

### `sources/arch-packaging/aurweb/aurweb/pkgbase/validate.py`

- Status: `OK`
- Holds validation routines for pkgbase request submission inputs, primarily request comments and merge-target checks, and provides an HTTPException adapter for API endpoints.
- - `request(pkgbase, type, comments, merge_into, context)`: validates:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
