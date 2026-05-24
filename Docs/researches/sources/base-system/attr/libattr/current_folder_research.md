# Folder Research: sources/base-system/attr/libattr

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 8
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/attr/libattr/Makemodule.am`

- Status: `OK`
- Automake fragment that defines how `libattr.la` is built, versioned, and linked in the broader attr project.
- - `lib_LTLIBRARIES += libattr.la`: exports `libattr` as an installed libtool library.

### `sources/base-system/attr/libattr/attr_copy_action.c`

- Status: `OK`
- Parses `/etc/xattr.conf` (`SYSCONFDIR/xattr.conf`) into in-memory match rules and returns per-attribute copy policy decisions.
- - `ATTR_CONF`: absolute config path macro.

### `sources/base-system/attr/libattr/attr_copy_check.c`

- Status: `OK`
- Defines the default attribute-filter callback used by xattr copy helpers.
- - `attr_copy_check_permissions(const char *name, struct error_context *ctx)`:

### `sources/base-system/attr/libattr/attr_copy_fd.c`

- Status: `OK`
- Copies extended attributes from one open file descriptor to another using `flistxattr`/`fgetxattr`/`fsetxattr`.
- - `attr_copy_fd(src_path, src_fd, dst_path, dst_fd, check, ctx)`:

### `sources/base-system/attr/libattr/attr_copy_file.c`

- Status: `OK`
- Copies extended attributes from source path to destination path using link-aware xattr syscalls (`llistxattr`, `lgetxattr`, `lsetxattr`).
- - `attr_copy_file(src_path, dst_path, check, ctx)` mirrors `attr_copy_fd` logic for pathname workflows.

### `sources/base-system/attr/libattr/libattr.c`

- Status: `OK`
- Core compatibility implementation of the historical IRIX-style `attr_*` API on top of Linux extended attribute syscalls.
- - Namespace prefix mapping constants:

### `sources/base-system/attr/libattr/libattr.h`

- Status: `OK`
- Small internal forced-include header that supplies compile-time feature defines and self-provided capability macros.
- - Defines:

### `sources/base-system/attr/libattr/syscalls.c`

- Status: `OK`
- Provides legacy symbol-versioned wrappers for xattr operations that call raw syscalls for backwards compatibility (`ATTR_1.0` symbols).
- - `SYMVER` macro family:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
