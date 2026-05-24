# Folder Research: sources/base-system/acl/po

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 11
- Recursive files: 11
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/po/.gitignore`

- Status: `OK`
- Defines translation-build artifacts in `po/` that should not be committed (generated catalogs, gettext helper files, and temporary stamp files).
- - Ignores generated binaries: `*.gmo`.

### `sources/base-system/acl/po/LINGUAS`

- Status: `OK`
- Declares which translation locales are built/distributed for ACL’s gettext catalogs.
- - Active language catalogs: `de es fr gl ka pl sv`.

### `sources/base-system/acl/po/Makevars`

- Status: `OK`
- Provides gettext Makefile variables for the ACL `po/` directory: domain naming, source traversal assumptions, extraction keywords, and translator metadata.
- - `DOMAIN = $(PACKAGE)` sets message domain to package name.

### `sources/base-system/acl/po/de.po`

- Status: `OK`
- German (`de`) translation catalog for ACL user-facing messages from `libacl` and tools (`chacl`, `setfacl`, `getfacl`, `do_set`).
- - Header: `Project-Id-Version: acl-2.1.2`, `POT-Creation-Date: 2021-03-02`, `PO-Revision-Date: 2003-01-23`, `charset=UTF-8`.

### `sources/base-system/acl/po/es.po`

- Status: `OK`
- Spanish (`es`) gettext catalog for ACL libraries/tools command help and diagnostic output.
- - Header: `Project-Id-Version: acl-2.2.43.1`, `POT-Creation-Date: 2021-03-02`, `PO-Revision-Date: 2007-03-16`, `charset=utf-8`.

### `sources/base-system/acl/po/fr.po`

- Status: `OK`
- French (`fr`) translation catalog for ACL message domain, covering library errors and tool usage text.
- - Header: `Project-Id-Version: acl 2.2.53`, `POT-Creation-Date: 2022-11-16`, `PO-Revision-Date: 2022-11-16`, `charset=UTF-8`.

### `sources/base-system/acl/po/gl.po`

- Status: `OK`
- Galician (`gl`) translation catalog for ACL command-line and library messages.
- - Header: `Project-Id-Version: acl-2.2.43.1`, `POT-Creation-Date: 2021-03-02`, `PO-Revision-Date: 2007-03-16`, `charset=utf-8`.

### `sources/base-system/acl/po/ka.po`

- Status: `OK`
- Georgian (`ka`) localization for ACL tooling and library messages.
- - Header: `Project-Id-Version: acl 2.3.1`, `POT-Creation-Date: 2022-09-24`, `PO-Revision-Date: 2022-09-24`, `charset=UTF-8`, `X-Generator: Poedit 3.1.1`.

### `sources/base-system/acl/po/pl.po`

- Status: `OK`
- Polish (`pl`) gettext catalog for ACL package messages.
- - Header: `Project-Id-Version: acl-2.3.1`, `POT-Creation-Date: 2021-03-16`, `PO-Revision-Date: 2022-05-20`, `charset=UTF-8`.

### `sources/base-system/acl/po/sv.po`

- Status: `OK`
- Swedish (`sv`) translation catalog for ACL package messages.
- - File type/encoding: `text/x-po; charset=iso-8859-1` (latin1).

### `sources/base-system/acl/po/update-potfiles`

- Status: `OK`
- Shell helper script to regenerate `po/POTFILES.in` from source directories.
- - Shebang: `#!/bin/sh -e` (fail fast on command errors).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
