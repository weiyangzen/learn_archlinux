# Folder Research: sources/base-system/acl/m4

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/m4/.gitignore`

- Status: `OK`
- This `.gitignore` acts as a whitelist in `sources/base-system/acl/m4/`, explicitly keeping only three files tracked in this directory.
- - `!.gitignore`

### `sources/base-system/acl/m4/package_attrdev.m4`

- Status: `OK`
- Defines reusable Autoconf macros that validate presence of the `attr` development headers/libraries required by ACL build/configure flows.
- - `AC_PACKAGE_NEED_ATTR_ERROR_H`: checks `attr/error_context.h`; hard-fails on absence.

### `sources/base-system/acl/m4/visibility_hidden.m4`

- Status: `OK`
- Provides `AC_FUNC_GCC_VISIBILITY`, an Autoconf macro that detects compiler support for ELF visibility attributes and configures symbol export behavior.
- - `AC_FUNC_GCC_VISIBILITY`: main macro entrypoint.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
