# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/tests/test_filesystem.py

## Purpose
Validates filesystem-level sync APIs in Python bindings (`sync`, `start_sync`, `wait_sync` and `fs_*` aliases) by observing Btrfs superblock generation changes.

## Important symbols/config
- `touch(path)`: updates mtime/atime to force filesystem changes before sync calls.
- `TestFilesystem.super_generation()`: reads superblock marker (`_BHRfS_M`) and generation from fixed offsets in the mounted image.
- Test methods:
- `test_sync` / `test_fs_sync`: ensure sync increments generation.
- `test_start_sync` / `test_fs_start_sync`: ensure returned transid is newer than baseline.
- `test_wait_sync` / `test_fs_wait_sync`: verify waiting on explicit and implicit transid completion advances generation.

## Dependencies
- `btrfsutil` Python extension.
- Base fixture `tests.BtrfsTestCase` for mounted test image and path/FD permutations.
- Python stdlib `os`, `time`.

## Integration role
Covers binding fidelity for both legacy and `fs_`-prefixed API names, ensuring asynchronous sync plumbing is usable across accepted argument types (`str`, `bytes`, path-like, fd).

## Risks
- Superblock offset logic is tied to on-disk format expectations; format evolution could invalidate assumptions.
- Generation-based assertions may be timing-sensitive on unusual kernels/filesystem behavior.

## Study notes
- Tests intentionally duplicate methods to validate old/new API aliases remain behaviorally identical.
