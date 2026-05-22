# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/error.c

## Purpose
Implements Python-side error construction and the `btrfsutil.BtrfsUtilError` type layered on top of `OSError`.

## Important Symbols / Config
- `BtrfsUtilError` struct extends `PyOSErrorObject` with `btrfsutilerror` member.
- Entry helpers:
  - `SetFromBtrfsUtilError`
  - `SetFromBtrfsUtilErrorWithPath`
  - `SetFromBtrfsUtilErrorWithPaths`
- Error message composition merges `btrfs_util_strerror(err)` and `strerror(errno)` when different.
- `BtrfsUtilError_new` handles a 6-tuple convention where tuple slot 5 stores btrfs-specific code.
- Custom `tp_str` emits rich context with `filename`/`filename2` when present.

## Dependencies
- Uses `btrfs_util_strerror` and global `errno`.
- Depends on type registration in `module.c` (`tp_base = PyExc_OSError`, `PyType_Ready`).

## Integration Role
Central error translation layer used by all wrapper functions in `filesystem.c` and `subvolume.c`.

## Risks
- Correctness depends on `errno` state at call time; wrappers must call setters immediately after libbtrfsutil failure.
- String formatting paths must preserve reference counting to avoid GC issues (handled via `tp_traverse/tp_clear`).

## Study Notes
- The error object is GC-aware (`Py_TPFLAGS_HAVE_GC`) and supports full OSError-like behavior plus extra numeric code.
