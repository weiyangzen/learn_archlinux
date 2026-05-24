# Folder Research: sources/arch-packaging/archinstall/docs/_templates

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/docs/_templates/layout.html`

- Status: `OK`
- This file is a Sphinx theme template extension that injects one custom stylesheet into the HTML `<head>` for archinstall documentation pages.
- - `{% extends "!layout.html" %}`: Extends the active theme's base `layout.html` (the `!` tells Sphinx/Jinja to use the theme template, not a local one with the same name).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
