# Folder Research: sources/base-system/acl/examples

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 7
- Recursive files: 7
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/examples/Makefile`

- Status: `OK`
- Local build script for ACL example programs. It compiles small demonstration binaries against `libacl` without requiring the full project build system.
- - `CFLAGS = -g -Wall -I../include`: enables debug symbols, warnings, and includes ACL headers from the adjacent include tree.

### `sources/base-system/acl/examples/Makemodule.am`

- Status: `OK`
- Autotools distribution fragment that ensures example sources and docs are included in release archives.
- - `EXTRA_DIST += ...`: appends six example files to distribution payload.

### `sources/base-system/acl/examples/README`

- Status: `OK`
- Brief usage note introducing the ACL example directory and how to compile examples locally.
- - Declares directory contains "very simple examples" using `libacl`.

### `sources/base-system/acl/examples/copy-acl.c`

- Status: `OK`
- CLI utility sample that copies both access ACL and default ACL from a source file/directory to one or more destination paths.
- - `progname` global initialized with `basename(argv[0])` for contextual messages.

### `sources/base-system/acl/examples/copyperm.c`

- Status: `OK`
- Thin wrapper example around higher-level ACL/attr library routine `perm_copy_file()` to copy permission metadata from one file to another.
- - Custom error callback `error(struct error_context *ctx, const char *fmt, ...)` formats message and appends `strerror(errno)`.

### `sources/base-system/acl/examples/get-acl.c`

- Status: `OK`
- Example CLI to print ACL information for one or more paths, including owner/group metadata and directory default ACL entries.
- - Uses `stat()` to obtain `st_mode`, `st_uid`, `st_gid` and detect directories with `S_ISDIR`.

### `sources/base-system/acl/examples/set-acl.c`

- Status: `OK`
- Example CLI that parses ACL text and applies it as access ACL to one or more target files.
- - Parses ACL expression from `argv[1]` using `acl_from_text()`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
