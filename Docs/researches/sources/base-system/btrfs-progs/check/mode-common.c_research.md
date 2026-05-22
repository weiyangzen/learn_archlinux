# Research: sources/base-system/btrfs-progs/check/mode-common.c

## Purpose
Implements shared logic for checker modes: inode/link repair helpers, child-node validation, mode detection/reset, csum-tree reconstruction, extent-generation probing, and super/device consistency repair.

## Important Symbols/Config
- Global task state: `struct task_ctx g_task_ctx`.
- Prealloc/csum correctness path:
  - `check_prealloc_data_ref`, `check_prealloc_shared_data_ref`, `check_prealloc_extent_written`.
- Csum scanning/rebuild:
  - `count_csum_range`, `fill_csum_tree_from_one_fs_root`, `fill_csum_tree_from_fs`, `fill_csum_tree_from_extent`, `fill_csum_tree`.
- Inode/dir repair helpers:
  - `insert_inode_item`, `link_inode_to_lostfound`, `delete_corrupted_dir_item`, `detect_imode`, `reset_imode`, `repair_imode_common`.
- Metadata/block handling:
  - `check_child_node`, `reada_walk_down`, `reset_cached_block_groups`, `pin_metadata_blocks`, `exclude_metadata_blocks`.
- Accounting/orphan repairs:
  - `repair_dev_item_bytes_used`, `check_and_repair_super_num_devs`, `repair_subvol_orphan_item`.

## Dependencies
- Broad use of kernel-shared tree/path/transaction/backref/volume APIs.
- Depends on global options and context (`gfs_info`, `opt_check_repair`) and shared message utilities.

## Integration Role
Acts as common repair engine called by lowmem/original modes, ensuring critical fixes (inode mode, csum generation, device/super updates) behave consistently across checker paths.

## Risks
- Many functions mutate trees inside transactions; caller search paths become stale after COW and must be re-searched.
- Csum rebuild routines are I/O intensive and can be slow on large filesystems.
- Some repair fallbacks (e.g., generation fallback to transid) prefer progress over perfect provenance.

## Study Notes
The prealloc-extent checksum logic is intentionally conservative to reduce false positives when shared extents are partially written by other inodes.
