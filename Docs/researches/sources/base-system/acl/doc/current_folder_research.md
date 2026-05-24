# Folder Research: sources/base-system/acl/doc

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 9
- Recursive files: 9
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/doc/CHANGES`

- Status: `OK`
- Chronological release log for `acl` user-space package versions (~2.0.14 to 2.2.49), documenting bug fixes, behavior changes, portability updates, packaging adjustments, and documentation work.
- - Version anchors: `acl 2.2.49`, `2.2.48`, ... `2.0.x`.

### `sources/base-system/acl/doc/COPYING`

- Status: `OK`
- Repository license text for GNU GPL v2, plus package-level note that some `acl` components are GPL-2 while most are LGPL-2.1.
- - License identifier in content: GNU General Public License Version 2 (June 1991).

### `sources/base-system/acl/doc/COPYING.LGPL`

- Status: `OK`
- Primary license text for most `acl` package components under GNU LGPL v2.1, with note that some components are GPL-2 (see `COPYING`).
- - License identifier: GNU Lesser General Public License Version 2.1 (February 1999).

### `sources/base-system/acl/doc/INSTALL`

- Status: `OK`
- Generic GNU installation instructions (autoconf/automake workflow) included in the ACL package for configure/build/install, staging, portability, and cross-compilation guidance.
- - Primary workflow: `./configure && make && make install`.

### `sources/base-system/acl/doc/Makemodule.am`

- Status: `OK`
- Automake fragment declaring which documentation files are installed/distributed with ACL package tarballs.
- - `dist_doc_DATA +=` includes:

### `sources/base-system/acl/doc/TODO`

- Status: `OK`
- Tiny maintainer reminder file listing unresolved documentation tasks.
- - Action items:

### `sources/base-system/acl/doc/extensions.txt`

- Status: `OK`
- Describes non-POSIX extension APIs exposed by ACL user library via `<acl/libacl.h>`.
- - Header requirements:

### `sources/base-system/acl/doc/libacl.txt`

- Status: `OK`
- Internal design note for `libacl` object model and data-structure strategy.
- - Internal object classes discussed:

### `sources/base-system/acl/doc/old-acl.5`

- Status: `OK`
- Legacy manpage source (`acl(5)`) describing Linux POSIX-style ACL semantics, entry taxonomy, access-check algorithm, default ACL inheritance, mode-bit mapping, and utility/NFS interactions.
- - ACL tag types: `ACL_USER_OBJ`, `ACL_USER`, `ACL_GROUP_OBJ`, `ACL_GROUP`, `ACL_MASK`, `ACL_OTHER`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
