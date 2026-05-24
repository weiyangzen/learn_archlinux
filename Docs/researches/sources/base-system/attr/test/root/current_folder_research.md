# Folder Research: sources/base-system/attr/test/root

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/attr/test/root/getfattr.test`

- Status: `OK`
- This file is a root-required functional test script for `getfattr` symlink traversal semantics. It validates how extended attributes are read from regular files vs symbolic links under different flag combinations, inc...
- - `require_root`: hard precondition; test must run with root privileges.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
