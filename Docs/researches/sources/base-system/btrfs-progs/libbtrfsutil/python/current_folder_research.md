# Folder Research: sources/base-system/btrfs-progs/libbtrfsutil/python

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 12
- Recursive files: 17
- Direct child folders: 1

## Direct Child Folders

- `sources/base-system/btrfs-progs/libbtrfsutil/python/tests`

## Direct File Signals

### `sources/base-system/btrfs-progs/libbtrfsutil/python/.gitignore`

- Status: `OK`
- Defines local ignore rules for Python binding build artifacts and generated files in `libbtrfsutil/python`.
- - Ignores interpreter/build artifacts: `__pycache__`, `*.pyc`, `/build`, `/dist`.

### `sources/base-system/btrfs-progs/libbtrfsutil/python/MANIFEST.in`

- Status: `OK`
- Controls what extra files are included in source distributions for the Python bindings.
- - `include btrfsutilpy.h`

### `sources/base-system/btrfs-progs/libbtrfsutil/python/README.md`

- Status: `OK`
- Authoritative high-level documentation for `libbtrfsutil` C API and Python bindings: capabilities, usage examples, error model, and development/extension checklist.
- - Core Python error class: `BtrfsUtilError` (subclass of `OSError`, with `btrfsutilerror` code).

### `sources/base-system/btrfs-progs/libbtrfsutil/python/btrfsutilpy.h`

- Status: `OK`
- Shared internal header for the Python extension; centralizes object/type declarations, helper structs, and cross-file function prototypes.
- - `QgroupInherit` wrapper struct with `struct btrfs_util_qgroup_inherit *inherit`.

### `sources/base-system/btrfs-progs/libbtrfsutil/python/error.c`

- Status: `OK`
- Implements Python-side error construction and the `btrfsutil.BtrfsUtilError` type layered on top of `OSError`.
- - `BtrfsUtilError` struct extends `PyOSErrorObject` with `btrfsutilerror` member.

### `sources/base-system/btrfs-progs/libbtrfsutil/python/filesystem.c`

- Status: `OK`
- Implements Python wrappers for filesystem-level sync operations.
- - `filesystem_sync(path)` -> wraps `btrfs_util_fs_sync` / `_fd` variant.

### `sources/base-system/btrfs-progs/libbtrfsutil/python/module.c`

- Status: `OK`
- Defines module-wide glue: generic argument conversion utilities, method table registration, and module/type initialization.
- - `path_converter`:

### `sources/base-system/btrfs-progs/libbtrfsutil/python/qgroup.c`

- Status: `OK`
- Implements Python `QgroupInherit` type used to pass qgroup inheritance rules to subvolume create/snapshot operations.
- - Lifecycle:

### `sources/base-system/btrfs-progs/libbtrfsutil/python/setup.cfg`

- Status: `OK`
- Holds lightweight tooling configuration for Python style checks.
- - `[pycodestyle]`

### `sources/base-system/btrfs-progs/libbtrfsutil/python/setup.py`

- Status: `OK`
- Build/install script for the `btrfsutil` CPython extension, including code generation for constants and version gating.
- - `get_version()`:

### `sources/base-system/btrfs-progs/libbtrfsutil/python/subvolume.c`

- Status: `OK`
- Implements the bulk of Python bindings for subvolume/query operations and iterator/type abstractions.
- - Wrapper functions map Python APIs to libbtrfsutil calls:

### `sources/base-system/btrfs-progs/libbtrfsutil/python/version.py.in`

- Status: `OK`
- Template used to generate `version.py` with the Python binding version string.
- - Defines `btrfs_util_py_version = '@BTRFS_VERSION_PLAIN@'` placeholder.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
