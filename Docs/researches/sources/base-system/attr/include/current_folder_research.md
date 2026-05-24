# Folder Research: sources/base-system/attr/include

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 7
- Recursive files: 7
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/attr/include/Makemodule.am`

- Status: `OK`
- Automake fragment that defines attr public/private header handling. It registers headers for build-time distribution and installs a subset into `$(pkgincludedir)` after token substitution.
- - `noinst_HEADERS`: tracks six include headers as build artifacts but not direct install targets.

### `sources/base-system/attr/include/attributes.h`

- Status: `OK`
- Primary C API header for legacy libattr extended attribute operations, modeled for IRIX compatibility. It defines attribute data structures, operation flags, and function prototypes for path- and fd-based xattr access.
- - Compatibility:

### `sources/base-system/attr/include/error_context.h`

- Status: `OK`
- Defines a callback-driven error reporting abstraction so libattr tools can inject custom formatting, quoting, and memory handling for diagnostic output.
- - `struct error_context` callbacks:

### `sources/base-system/attr/include/libattr.h`

- Status: `OK`
- Declares higher-level libattr copy/action APIs for propagating extended attributes between files/fds with configurable permission/error policy.
- - Forward declaration: `struct error_context`.

### `sources/base-system/attr/include/misc.h`

- Status: `OK`
- Utility header for common helper routines used across attr userland code: dynamic buffer growth, quoting/unquoting, and line-oriented input reading.
- - Memory helper:

### `sources/base-system/attr/include/nls.h`

- Status: `OK`
- Localization shim header that conditionally enables gettext translation macros while providing no-op fallbacks when NLS support is disabled.
- - Includes `misc.h`, then conditionally includes `<libintl.h>` if `ENABLE_NLS` is set.

### `sources/base-system/attr/include/walk_tree.h`

- Status: `OK`
- Declares a reusable filesystem tree traversal API with configurable symlink and recursion semantics, plus callback status flags for per-node processing.
- - Walk option flags:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
