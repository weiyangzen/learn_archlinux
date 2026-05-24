# Folder Research: sources/arch-packaging/aurweb/templates/packages

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/templates/packages/index.html`

- Status: `OK`
- Main AUR package listing/search results page template. It handles three states:
- - validation/search errors,

### `sources/arch-packaging/aurweb/templates/packages/show.html`

- Status: `OK`
- Package detail page template for a single package view. It composes the search header, package identity/details, actions, metadata, and comment system entrypoints.
- - Template inheritance: `{% extends "partials/layout.html" %}` and `pageContent` block.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
