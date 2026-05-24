# Folder Research: sources/base-system/attr/po

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 13
- Recursive files: 13
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/attr/po/.gitignore`

- Status: `OK`
- Defines generated translation artifacts in `po/` that should not be versioned.
- - Ignores gettext build outputs: `*.gmo`, `*.sed`, `*.sin`, `stamp-po`.

### `sources/base-system/attr/po/LINGUAS`

- Status: `OK`
- Declares enabled translation locales for gettext catalog build/install.
- - Primary locales: `cs de es fr gl ka nl pl sv`.

### `sources/base-system/attr/po/Makevars`

- Status: `OK`
- Provides GNU gettext `po/` directory variables and extraction policy for message catalog generation.
- - `DOMAIN = $(PACKAGE)` binds gettext domain to package name.

### `sources/base-system/attr/po/cs.po`

- Status: `OK`
- Czech message catalog for attr CLI/library user-facing text.
- - Header: `Language: cs`, `charset=UTF-8`.

### `sources/base-system/attr/po/de.po`

- Status: `OK`
- German translation catalog for attr tooling and supporting library diagnostics.
- - Header: `Language: de`, `charset=UTF-8`.

### `sources/base-system/attr/po/es.po`

- Status: `OK`
- Spanish localization catalog for attr command-line messaging.
- - Header: `Language: es`, `charset=utf-8`.

### `sources/base-system/attr/po/fr.po`

- Status: `OK`
- French message catalog for attr package programs and related copy/diagnostic paths.
- - Header: `Language: fr`, `charset=UTF-8`, plural forms defined.

### `sources/base-system/attr/po/gl.po`

- Status: `OK`
- Galician translation catalog for attr utility messages.
- - Header: `Language: gl`, `charset=utf-8`.

### `sources/base-system/attr/po/ka.po`

- Status: `OK`
- Georgian localization catalog for attr tools, recently added/maintained compared with older locale files.
- - Header: `Language: ka`, `charset=UTF-8`, plural forms configured.

### `sources/base-system/attr/po/nl.po`

- Status: `OK`
- Dutch message catalog for attr package command interactions.
- - Header: `Language: nl`, `charset=UTF-8`, plural forms defined.

### `sources/base-system/attr/po/pl.po`

- Status: `OK`
- Polish translation catalog for attr utilities and related diagnostics.
- - Header: `Language: pl`, `charset=UTF-8`.

### `sources/base-system/attr/po/sv.po`

- Status: `OK`
- Swedish localization catalog for attr command-line text.
- - Header: `Language: sv`, `charset=iso-8859-1` (legacy encoding).

### `sources/base-system/attr/po/update-potfiles`

- Status: `OK`
- Maintainer helper script that regenerates `po/POTFILES.in` from source tree file discovery.
- - Shebang: `#!/bin/sh -e` (exit on error).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
