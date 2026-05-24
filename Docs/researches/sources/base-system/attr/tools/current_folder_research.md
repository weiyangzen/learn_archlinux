# Folder Research: sources/base-system/attr/tools

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/attr/tools/Makemodule.am`

- Status: `OK`
- Automake fragment that wires CLI tool targets for the `attr` package into the build. It centralizes linker inputs and declares the three binaries produced from the `tools/` directory.
- - `tools_ldadd`: shared linker flags for all three tools; expands to `$(LDADD) libattr.la libmisc.la $(LTLIBINTL)`.

### `sources/base-system/attr/tools/attr.c`

- Status: `OK`
- Implements the legacy `attr` command-line utility for manipulating filesystem extended attributes on a single path. Supports set/get/remove/list operations with optional symlink handling and attribute namespace flags.
- - Operation constants: `SETOP`, `GETOP`, `REMOVEOP`, `LISTOP`.

### `sources/base-system/attr/tools/getfattr.c`

- Status: `OK`
- Implements `getfattr`, a Linux extended-attribute inspection tool that can query specific attributes or enumerate/filter/dump attributes across one or more paths, including recursive tree traversal.
- - CLI spec:

### `sources/base-system/attr/tools/setfattr.c`

- Status: `OK`
- Implements `setfattr`, a Linux extended-attribute mutation tool that sets/removes attributes on files and can restore batches from a dump-style stream/file.
- - CLI specs:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
