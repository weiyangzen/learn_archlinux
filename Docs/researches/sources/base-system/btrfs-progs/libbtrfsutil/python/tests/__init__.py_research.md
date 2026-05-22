# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/tests/__init__.py

## Purpose
Shared test harness for `libbtrfsutil` Python integration tests. It sets up disposable loopback Btrfs filesystems, privilege helpers, and path/FD argument permutations used by all test modules.

## Important symbols/config
- `HAVE_PATH_LIKE`: feature gate for `PurePath` / `__fspath__` support.
- `NOBODY_UID`, `skipUnlessHaveNobody`: detects presence of `nobody` user and conditionally skips unprivileged tests.
- `drop_privs()` / `regain_privs()`: context managers that switch effective UID for privilege-sensitive API coverage.
- `BtrfsTestCase` (`@unittest.skipIf(os.geteuid() != 0, 'must be run as root')`): base class that requires root and manages test filesystem lifecycle.
- `BtrfsTestCase.mount_btrfs()`: creates a 4 GiB sparse image, runs `mkfs.btrfs`, mounts loop device with `user_subvol_rm_allowed`.
- `BtrfsTestCase.path_or_fd(path, open_flags)`: yields path as `str`, `bytes`, optional `PurePath`, and opened FD for API polymorphism testing.

## Dependencies
- Python stdlib: `contextlib`, `os`, `pathlib`, `pwd`, `subprocess`, `tempfile`, `unittest`.
- System tools: `mkfs.btrfs`, `mount`, `umount`.
- Root privileges and loopback mount support in the environment.

## Integration role
This file is the core fixture layer for `test_filesystem.py`, `test_qgroup.py`, and `test_subvolume.py`. It standardizes setup/teardown and enforces that all public APIs accept both pathname and file-descriptor inputs.

## Risks
- Assumes UID 0 can always be restored (`os.seteuid(0)`); constrained containers may fail.
- Test cleanup relies on `umount -R`; partial mount failures can leave artifacts.
- Hardcoded 4 GiB image size increases disk and runtime costs.

## Study notes
- `mkfs` path resolution prefers local build artifact `../../mkfs.btrfs` before system binary.
- `_mountpoints` list allows multiple mounts per test and centralized teardown.
