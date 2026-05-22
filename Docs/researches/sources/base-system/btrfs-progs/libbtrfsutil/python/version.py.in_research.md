# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/version.py.in

## Purpose
Template used to generate `version.py` with the Python binding version string.

## Important Symbols / Config
- Defines `btrfs_util_py_version = '@BTRFS_VERSION_PLAIN@'` placeholder.

## Dependencies
- Placeholder expansion depends on the parent build/configure system (outside this file).
- `setup.py:get_version()` imports generated `version.py` at build/package time.

## Integration Role
Bridges project release versioning into Python packaging metadata.

## Risks
- If configure/generation is skipped, `setup.py` fails for normal build commands.

## Study Notes
- Minimal one-variable module, deliberately simple to keep version retrieval robust.
