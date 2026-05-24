# Folder Research: sources/base-system/btrfs-progs/libbtrfsutil/python/tests

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/libbtrfsutil/python/tests/.pylintrc`

- Status: `OK`
- Minimal pylint configuration scoped to Python tests for `libbtrfsutil`; keeps linting aligned with extension-module naming and line-length conventions used in this test suite.
- - `[MASTER] extension-pkg-allow-list=btrfsutil`: allows importing the compiled extension package during linting.

### `sources/base-system/btrfs-progs/libbtrfsutil/python/tests/__init__.py`

- Status: `OK`
- Shared test harness for `libbtrfsutil` Python integration tests. It sets up disposable loopback Btrfs filesystems, privilege helpers, and path/FD argument permutations used by all test modules.
- - `HAVE_PATH_LIKE`: feature gate for `PurePath` / `__fspath__` support.

### `sources/base-system/btrfs-progs/libbtrfsutil/python/tests/test_filesystem.py`

- Status: `OK`
- Validates filesystem-level sync APIs in Python bindings (`sync`, `start_sync`, `wait_sync` and `fs_*` aliases) by observing Btrfs superblock generation changes.
- - `touch(path)`: updates mtime/atime to force filesystem changes before sync calls.

### `sources/base-system/btrfs-progs/libbtrfsutil/python/tests/test_qgroup.py`

- Status: `OK`
- Exercises qgroup inheritance support in subvolume creation/snapshot APIs and verifies basic `QgroupInherit` object behavior.
- - `TestQgroup.test_subvolume_inherit`: builds `QgroupInherit`, adds group `5`, passes to `create_subvolume`.

### `sources/base-system/btrfs-progs/libbtrfsutil/python/tests/test_subvolume.py`

- Status: `OK`
- Comprehensive integration test suite for subvolume-related Python bindings, including API aliases, privilege modes, recursive operations, iterator behavior, and race resilience.
- - `TestSubvolume` (extends `BtrfsTestCase`) contains broad API parity checks between old names (`create_subvolume`, `delete_subvolume`, etc.) and new names (`subvolume_create`, `subvolume_delete`, etc.).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
