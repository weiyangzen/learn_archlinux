# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/filesystem.c

## Purpose
Implements Python wrappers for filesystem-level sync operations.

## Important Symbols / Config
- `filesystem_sync(path)` -> wraps `btrfs_util_fs_sync` / `_fd` variant.
- `start_sync(path)` -> wraps `btrfs_util_fs_start_sync` / `_fd`, returns `transid` (`uint64_t`).
- `wait_sync(path, transid=0)` -> wraps `btrfs_util_fs_wait_sync` / `_fd`.
- All parsers use `path_converter` with `.allow_fd = true`.

## Dependencies
- Depends on `path_converter/path_cleanup` and `SetFromBtrfsUtilErrorWithPath`.
- Linked to `libbtrfsutil` APIs for FS sync semantics.

## Integration Role
Provides method implementations bound in `module.c` as `sync`/`fs_sync`, `start_sync`/`fs_start_sync`, `wait_sync`/`fs_wait_sync`.

## Risks
- Behavior differences between path and fd call-sites are inherited from libbtrfsutil/kernel and not abstracted here.
- Large `transid` values are surfaced as Python integers, but callers must treat them as opaque transaction identifiers.

## Study Notes
- Wrapper pattern is consistent: parse -> dispatch path/fd -> map error -> cleanup -> return Python object.
