# Research: sources/base-system/btrfs-progs/kernel-shared/tree-checker.c

## Purpose
Comprehensive metadata integrity checker for Btrfs leaf/node blocks and selected item payloads. Designed to catch corruption/fuzzed content early during tree block reads.

## Important Symbols / Config
- Error reporters with rich context:
  - `generic_err`, `file_extent_err`, `dir_item_err`, `block_group_err`, `chunk_err`, `dev_item_err`, `extent_err`.
- Major item validators:
  - file extents: `check_extent_data_item`
  - checksum items: `check_csum_item`
  - dir/xattr items: `check_dir_item`
  - block groups/chunks: `check_block_group_item`, `btrfs_check_chunk_valid`, `check_leaf_chunk_item`
  - device items/extents: `check_dev_item`, `check_dev_extent_item`
  - inode/root/extent refs and structures: `check_inode_item`, `check_root_item`, `check_extent_item`, `check_simple_keyed_refs`, `check_extent_data_ref`, `check_inode_ref`, `check_raid_stripe_extent`
- Leaf/node orchestrators:
  - `__btrfs_check_leaf`, `btrfs_check_leaf`
  - `__btrfs_check_node`, `btrfs_check_node`
- Owner/parent consistency:
  - `btrfs_check_eb_owner`
  - `btrfs_verify_level_key`
- Status-based returns via `enum btrfs_tree_block_status` with errno wrappers mapping non-clean to `-EUCLEAN`.
- Behavior toggles:
  - skips some checks when `fs_info->skip_leaf_item_checks` or temporary super magic in mkfs/init extent-tree scenarios.

## Dependencies
- Extensive use of accessors, filesystem feature flags, RAID profile tables, overflow helpers, misc math helpers, print-tree debug output, and message macros.

## Integration Role
Critical safety layer before higher-level code consumes metadata. Reduces repeated per-caller sanity checks and localizes corruption diagnostics.

## Risks
- High complexity and evolving on-disk format coverage; incomplete updates can cause false positives/negatives.
- Some checks intentionally relaxed for compatibility/mountability, creating tradeoffs between strictness and usability.
- Error paths print full tree dumps, which is useful but can be expensive in pathological cases.

## Study Notes
- Checker enforces key order, item boundary monotonicity, alignment, feature-flag consistency, and overlap constraints.
- Includes userspace-specific modifications (comments marked MODIFIED) to account for btrfs-progs differences from kernel state handling.
