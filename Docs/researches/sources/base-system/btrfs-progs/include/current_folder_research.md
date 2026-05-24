# Folder Research: sources/base-system/btrfs-progs/include

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/include/kerncompat.h`

- Status: `OK`
- `kerncompat.h` is the userspace kernel-compatibility shim for `btrfs-progs`. It provides Linux-kernel-like types, macros, lightweight stubs, and helper functions so shared code can compile and run in userspace without...
- - Core type and annotation compatibility: `u8/u16/u32/u64`, `s32/s64`, `sector_t`, `__bitwise`, `__force`, `__printf`, `__cold`, `__init`, `__user`, `__pure`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
