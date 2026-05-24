# Folder Research: sources/arch-packaging/aurweb/templates/tos

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/templates/tos/index.html`

- Status: `OK`
- This template renders the AUR Terms of Service gating page shown to authenticated users when one or more legal/terms documents were revised and not yet accepted. It blocks normal progression until the user explicitly...
- - Template inheritance: `{% extends "partials/layout.html" %}` with content injected into `{% block pageContent %}`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
