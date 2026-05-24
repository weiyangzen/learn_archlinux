# Folder Research: sources/base-system/acl/include

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/include/Makemodule.am`

- Status: `OK`
- Automake fragment that declares ACL public/internal headers and custom install/uninstall logic for exported headers.
- - `noinst_HEADERS`: lists internal header set staged in build (`include/libacl.h`, `include/acl.h`, `include/acl_ea.h`, `include/misc.h`, `include/walk_tree.h`).

### `sources/base-system/acl/include/acl.h`

- Status: `OK`
- Primary public POSIX ACL API header (`sys/acl.h` style) defining core ACL types, constants, and object/entry/permission/file operations.
- - Opaque handle types: `acl_t`, `acl_entry_t`, `acl_permset_t` (forward-declared structs).

### `sources/base-system/acl/include/acl_ea.h`

- Status: `OK`
- Defines Linux extended-attribute (xattr) wire representation for POSIX ACLs and helper size/count utilities.
- - Xattr keys:

### `sources/base-system/acl/include/libacl.h`

- Status: `OK`
- Public libacl extension header layered on `<sys/acl.h>` with convenience APIs, comparison/check helpers, text formatting options, and permission-copy utilities.
- - Includes `<sys/acl.h>` and provides additive API.

### `sources/base-system/acl/include/misc.h`

- Status: `OK`
- Internal utility header for allocation helpers, string quoting/parsing, UID/GID token resolution, line reading, symbol visibility, and NLS macros.
- - Visibility macro:

### `sources/base-system/acl/include/walk_tree.h`

- Status: `OK`
- Declares a filesystem tree-walking interface with configurable traversal flags and callback dispatch for ACL-related recursive operations.
- - Traversal behavior flags:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
