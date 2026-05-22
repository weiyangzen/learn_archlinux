# Research: sources/base-system/btrfs-progs/mkfs/common.c

## Purpose
Implements low-level mkfs bootstrap: creates the temporary-signature superblock, initial tree roots/items, first system chunk mapping, optional free-space/block-group trees, and device suitability checks.

## Important symbols/config
- Root object mapping table: `reference_root_table[]` maps mkfs block enums to btrfs root object IDs.
- Core creation helpers:
  - `btrfs_write_empty_tree`: writes empty fs/csum roots.
  - `btrfs_create_tree_root`: emits root-tree root items for all created trees.
  - `create_free_space_tree`, `create_block_group_tree`: optional feature-dependent trees.
  - `mkfs_blocks_add/remove`: sorted block enum set management.
  - `zoned_system_group_offset`: chooses non-conflicting zone for initial system chunk on zoned media.
- Main constructor: `make_btrfs(int fd, struct btrfs_mkfs_config *cfg)`
  - Generates/parses UUIDs.
  - Places initial tree blocks into one temporary system chunk.
  - Builds extent/chunk/dev trees and super `sys_chunk_array`.
  - Writes temporary magic (`BTRFS_MAGIC_TEMPORARY`) then fsyncs.
- Sizing/validation:
  - `btrfs_min_dev_size`: profile/zoned-aware conservative minimum size model.
  - `is_swap_device`, `check_overwrite`, `check_btrfs_signature_zoned`.
  - `test_dev_for_mkfs`, `test_status_for_mkfs`, `test_minimum_size`.

## Dependencies
- Heavy usage of `kernel-shared` tree/chunk/extent accessors and disk I/O helpers.
- `blkid` probing for existing signatures/partition tables.
- Device/mount checks from `common/device-utils.h` and `common/open-utils.h`.

## Integration role
`main.c` assembles `btrfs_mkfs_config` and calls `make_btrfs` as stage-1 image creation. Later stages reopen this temporary filesystem and migrate metadata/data into final block-group layout.

## Risks
- Feature compatibility coupling is strict (e.g., block-group tree, extent-tree-v2, remap-tree); wrong flags can produce inconsistent early trees.
- Zoned handling relies on correct zone geometry and blkid behavior; code includes workaround paths but failures can still be ambiguous.
- Overwrite detection has probe fallback complexity; false negatives are mitigated but not impossible.

## Study notes
- The file intentionally creates exactly one initial system chunk then expects later transactions (in `main.c`) to allocate final profile chunks and re-COW trees out of temporary chunks.
- Extent-tree-v2 and remap-tree handling reuses/extends block-group item semantics (`chunk_objectid`, v2 item format).
