# Research: `sources/base-system/btrfs-progs/kernel-shared/disk-io.h`

## Purpose
Declares Btrfs userspace disk/tree I/O lifecycle APIs: opening filesystem trees, reading/writing tree blocks and superblocks, root setup/lookup, checksum utilities, and teardown/cache cleanup.

## Important symbols and config
- Open flags: `enum btrfs_open_ctree_flags`.
  - Controls recovery modes, partial opens, checksum behavior, device scanning, root selection, super handling, transid tolerance, and block-group loading.
- Superblock read flags: `enum btrfs_read_sb_flags`.
- Mirror constants and helpers:
  - `BTRFS_SUPER_MIRROR_MAX`, `BTRFS_SUPER_MIRROR_SHIFT`, `BTRFS_SB_MIRROR_OFFSET`, `btrfs_sb_offset()`.
- Main entry points:
  - `open_ctree()`, `open_ctree_fd()`, `open_ctree_fs_info()`, `close_ctree_fs_info()`.
  - `btrfs_setup_chunk_tree_and_device_map()`, `btrfs_setup_all_roots()`.
  - `read_tree_block()`, `btrfs_read_extent_buffer()`, `write_tree_block()`.
  - `btrfs_check_super()`, `btrfs_read_dev_super()`, `write_all_supers()`.
- Root/query helpers:
  - `btrfs_read_fs_root(_no_cache)`, `btrfs_global_root`, `btrfs_csum_root`, `btrfs_extent_root`, `btrfs_block_group_root()`.

## Dependencies
- Depends on `ctree.h` core types and all tree/device/chunk machinery implemented in related kernel-shared/common modules.
- Exposes interfaces used by tools that need direct filesystem image manipulation or inspection.

## Integration role
- Serves as the API boundary between high-level commands and low-level disk/tree state transitions.
- Encapsulates how a tool decides between strict validation and recovery/partial modes.
- Coordinates root trees, global root variants (including EXTENT_TREE_V2 offsets), and superblock mirror semantics.

## Risks and caveats
- Flag combinations materially change safety properties (e.g., skipping checksum checks, ignoring transid/fsid mismatches, partial opens).
- Consumers must pick flags intentionally to avoid silently accepting inconsistent metadata.
- Many APIs assume properly initialized `btrfs_fs_info` and device map state.

## Study notes
- Keep a matrix of `OPEN_CTREE_*` flags and their failure/leniency behavior for each tool mode.
- `btrfs_block_group_root()` abstracts compatibility split between block-group tree and classic extent root paths.
- Cross-reference with `disk-io.c` to understand exact error paths and cleanup guarantees for each declaration.
