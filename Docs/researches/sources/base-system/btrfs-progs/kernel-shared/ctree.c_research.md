# Research: sources/base-system/btrfs-progs/kernel-shared/ctree.c

## Purpose
Core B-tree engine for Btrfs metadata: path search, COW of tree blocks, node/leaf split-balance operations, insertion/deletion, and tree traversal helpers.

## Important Symbols / Config
- Path management: `btrfs_alloc_path`, `btrfs_release_path`, `btrfs_free_path`.
- Search/traversal:
  - `btrfs_search_slot`, `btrfs_search_slot_for_read`, `btrfs_bin_search`, `btrfs_find_item`.
  - `btrfs_next_sibling_tree_block`, `btrfs_prev_leaf`, `btrfs_previous_item`, `btrfs_previous_extent_item`.
- COW and ref update flow:
  - `btrfs_cow_block`, `__btrfs_cow_block`, `update_ref_for_cow`, `btrfs_block_can_be_shared`.
- Rebalancing/splitting:
  - Node: `push_node_left`, `balance_node_right`, `split_node`, `insert_new_root`.
  - Leaf: `push_leaf_left`, `push_leaf_right`, `split_leaf`, `copy_for_split`.
- Item mutation APIs:
  - `btrfs_insert_empty_items`, `btrfs_insert_item`, `btrfs_split_item`, `btrfs_extend_item`, `btrfs_truncate_item`, `btrfs_del_items`, `btrfs_del_ptr`.
- Utility functions:
  - checksum metadata helpers (`btrfs_super_csum_*`, `btrfs_get_num_csums`).
  - key comparison (`btrfs_comp_cpu_keys`).

## Dependencies
- Includes `ctree.h`, `disk-io.h`, `transaction.h`, `print-tree.h`, `tree-checker.h`, `volumes.h`, messaging/internal headers.
- Calls extent allocator/ref APIs declared in `ctree.h` and related modules.

## Integration Role
This file is the central metadata mutation/search primitive for higher-level inode/dir/root/extent operations. Many other kernel-shared files assume its search-path and item-layout invariants.

## Risks
- Very high complexity; balancing/COW corner cases can corrupt trees if invariants drift.
- Numerous `BUG_ON`/hard assertions: corrupt inputs or integration mistakes may cause abrupt termination.
- Concurrency/transaction assumptions are implicit (generation checks, shareable root behavior).

## Study Notes
- Study in layers: search model -> split/balance mechanics -> item move/update pointer arithmetic.
- `leaf_data_end`, item offset adjustments, and low-key fixups are key invariants to verify when modifying logic.
