# Research: sources/base-system/btrfs-progs/check/common.h

## Purpose
Defines shared in-memory record types and helper APIs used by Btrfs checkers to reconcile chunk, block-group, and device-extent metadata from on-disk trees.

## Important Symbols/Config
- `struct block_group_record`, `struct chunk_record`, `struct device_extent_record`: normalized records for on-disk items.
- `struct block_group_tree`, `struct device_extent_tree`: cache trees with orphan-tracking lists.
- `btrfs_chunk_record_size(int num_stripes)`: required allocator-size helper for variable-length `chunk_record`.
- `check_num_stripes(u64 type, int num_stripes)`: validates RAID stripe counts (incl. RAID5/6 minimums).
- Factories: `btrfs_new_chunk_record`, `btrfs_new_block_group_record`, `btrfs_new_device_extent_record`.
- Top-level cross-check entrypoint: `check_chunks(...)`.

## Dependencies
- Btrfs kernel-shared metadata/types (`ctree.h`, UUID constants, block-group flags).
- Cache/list infrastructure (`extent-cache.h`, `cache_tree`, `list_head`, `extent_io_tree`).
- Global fs context via `extern struct btrfs_fs_info *gfs_info`.

## Integration Role
Shared contract used by check implementations to build temporary indexes and detect orphan/mismatched references across chunk tree, extent tree, and device tree.

## Risks
- `chunk_record` uses flexible trailing stripes; incorrect allocation size can corrupt memory.
- Orphan-list bookkeeping is stateful; list misuse can hide true orphan conditions.
- Validation here is structural only; semantic correctness relies on higher-level check functions.

## Study Notes
The comments on `no_chunk_orphans`/`no_device_orphans` explain the checker’s two-pass orphan detection strategy and are key for understanding later repair decisions.
