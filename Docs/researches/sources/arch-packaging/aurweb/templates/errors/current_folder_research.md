# Folder Research: sources/arch-packaging/aurweb/templates/errors

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/templates/errors/404.html`

- Status: `OK`
- Renders AUR's HTTP 404 page and adds package-specific recovery guidance when the missing route corresponds to a package base clone URL.
- - Template inheritance: `{% extends 'partials/layout.html' %}` and `pageContent` block.

### `sources/arch-packaging/aurweb/templates/errors/500.html`

- Status: `OK`
- Renders AUR's HTTP 500 error page with generic apology text and optional traceback output for debugging.
- - Template inheritance: `{% extends "partials/layout.html" %}` and `pageContent` block.

### `sources/arch-packaging/aurweb/templates/errors/503.html`

- Status: `OK`
- Renders a maintenance-mode HTTP 503 page with a short reassurance message.
- - Template inheritance: `{% extends 'partials/layout.html' %}` with `pageContent` block.

### `sources/arch-packaging/aurweb/templates/errors/detail.html`

- Status: `OK`
- Renders a generic detailed error page showing status code, phrase, and exception detail text.
- - Template inheritance: `{% extends 'partials/layout.html' %}` and `pageContent` block.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
