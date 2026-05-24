# Folder Research: sources/base-system/attr/man

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 11
- Direct child folders: 2

## Direct Child Folders

- `sources/base-system/attr/man/man1`
- `sources/base-system/attr/man/man3`

## Direct File Signals

### `sources/base-system/attr/man/Makemodule.am`

- Status: `OK`
- This Automake module wires manpage submodules (`man1`, `man3`) and defines a custom `install-data-hook` that creates additional manpage symlinks for commands/interfaces documented under alternate names.
- - `include man/man1/Makemodule.am` and `include man/man3/Makemodule.am`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
