# Research: sources/base-system/btrfs-progs/mkfs/rootdir.h

## Purpose
Public interface for `--rootdir` population and related helpers (subvolume directives, inode flag directives, sizing, shrink).

## Important symbols/config
- Compression defaults/max levels:
  - ZLIB default/max: `3/9`
  - ZSTD default/max: `3/15`
- `struct rootdir_subvol`:
  - Relative dir path under source root.
  - Host inode identity (`st_dev`, `st_ino`) for dedup/validation.
  - `is_default`, `readonly` behavior bits.
- `struct rootdir_inode_flags_entry`:
  - Target path + inode identity.
  - Per-inode flags: `nodatacow`, `nodatasum`.
- Public functions:
  - Validation (`btrfs_mkfs_validate_subvols`, `btrfs_mkfs_validate_inode_flags`).
  - Population (`btrfs_mkfs_fill_dir`).
  - Sizing (`btrfs_mkfs_size_dir`).
  - Post-fill shrink (`btrfs_mkfs_shrink_fs`).

## Dependencies
- Linux path/limit types, list API, compression enum from kernel-shared headers.
- Trans/root/fs_info structs from btrfs core internals.

## Integration role
Defines the data contract between command-line option parsing (`main.c`) and directory import engine (`rootdir.c`).

## Risks
- `PATH_MAX`-sized embedded buffers can reject long paths and require caller-side error handling.
- Option semantics are strict; invalid combinations are expected to be pre-screened in `main.c`.

## Study notes
- Header intentionally keeps only externally-used structures; traversal/compression internals stay private in `rootdir.c`.
