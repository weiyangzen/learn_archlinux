# Research: sources/base-system/btrfs-progs/mkfs/rootdir.c

## Purpose
Implements `mkfs --rootdir` filesystem population: traverses source tree, creates inodes/links/subvolumes/xattrs/file extents, applies inode flags, supports optional compression/reflink optimizations, estimates required size, and provides single-device post-fill shrink logic.

## Important symbols/config
- Global traversal state:
  - `current_path` stack (`rootdir_path_push/pop`) tracks parent directory inode per nftw depth.
  - `hardlink_root` rb-tree avoids duplicate inode creation for hard links (scoped by `(root, st_dev, st_ino)` to respect subvolume boundaries).
- Metadata conversion helpers:
  - `stat_to_inode_item`, `update_inode_item`, `read_inode_item`, `ftype_to_btrfs_type`.
- File data write paths:
  - `add_file_items` -> `add_file_item_extent`.
  - Optional compression (`zlib/lzo/zstd`) for inline and regular extents.
  - Optional reflink path `do_reflink_write` (FICLONERANGE onto mapped destination stripes).
  - Optional checksum fast-path via `BTRFS_IOC_GET_CSUMS` when source is compatible btrfs.
  - Extent insertion and csum updates through `insert_reserved_file_extent`.
- Subvolume and flags:
  - `btrfs_mkfs_validate_subvols`, `btrfs_mkfs_validate_inode_flags`.
  - `ftw_add_subvol`, `set_default_subvolume`, `search_and_update_inode_flags`.
- Top-level entry:
  - `btrfs_mkfs_fill_dir`: validates compression mode, initializes globals, traverses with `nftw`, applies default subvolume feature flag, frees hardlink map.
- Sizing/shrink utilities:
  - `btrfs_mkfs_size_dir`: inode/data-driven conservative estimate over `min_dev_size`.
  - `btrfs_mkfs_shrink_fs`: finds last dev extent end and updates device/super sizes; can `ftruncate` regular file backing.

## Dependencies
- Kernel-shared inode/tree/extent/chunk/free-space APIs.
- Linux filesystem syscalls (`nftw`, `xattr`, `lseek SEEK_DATA/SEEK_HOLE`, `ioctl`).
- Optional compression libraries via build flags (`zlib`, `lzo`, `zstd`).

## Integration role
Called by `main.c` after base filesystem structures are ready. It is the content ingestion plane for file-backed image creation and advanced options (`--subvol`, `--inode-flags`, `--compress`, `--reflink`, `--shrink`).

## Risks
- Uses global mutable state for traversal/options; reentrancy is not intended.
- Compression/reflink/csum fast-path has many fallback branches; subtle behavior depends on alignment and kernel ioctl support.
- Hardlink bookkeeping relies on accurate host `st_nlink`/inode identity; edge cases across bind mounts or unusual filesystems may affect dedup behavior.
- Size estimation is intentionally conservative and can overallocate before shrink.

## Study notes
- Cross-subvolume hardlinks are intentionally broken into independent inodes because btrfs cannot hardlink across subvolume boundaries.
- File extent max chunking (`MAX_EXTENT_SIZE = 1M`) is tuned for mkfs-time temporary block-group constraints, not runtime optimal extent length.
- GET_CSUMS optimization can avoid data hashing on destination when source/destination checksum format and sectorsize match.
