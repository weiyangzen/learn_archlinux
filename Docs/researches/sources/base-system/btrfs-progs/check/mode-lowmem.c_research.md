# Research: sources/base-system/btrfs-progs/check/mode-lowmem.c

## Purpose
Implements the low-memory Btrfs checker/repair workflow: tree walking, inode/dir/extent/backref validation, chunk-device-blockgroup reconciliation, and optional transactional repairs with path re-seek logic.

## Important Symbols/Config
- Global state: `last_allocated_chunk`, `total_used`, `found_free_ino_cache`.
- Traversal skeleton:
  - `update_nodes_refs`, `walk_down_tree`, `walk_up_tree`, `check_btrfs_root`.
- Leaf/inode checking:
  - `process_one_leaf`, `check_inode_item`, `check_inode_ref`, `check_inode_extref`, `check_dir_item`, `check_file_extent`.
- Extent/backref validation:
  - `check_tree_block_ref`, `check_extent_data_item`, `check_extent_item`, `check_tree_block_backref`, `check_extent_data_backref`, `check_shared_*_backref`.
- Repair helpers:
  - `repair_ternary_lowmem`, `repair_inode_item_missing`, `repair_inode_nlinks_lowmem`, `repair_inode_nbytes_lowmem`, `repair_dir_isize_lowmem`, `repair_extent_data_item`, `repair_extent_item`, `repair_extent_item_generation`, `repair_inode_gen_lowmem`.
- Metadata overwrite-avoidance flow:
  - `avoid_extents_overwrite`, `force_cow_in_new_chunk`, `end_avoid_extents_overwrite`.
- Top-level entrypoints:
  - `check_fs_roots_lowmem`, `check_chunks_and_extents_lowmem`.

## Dependencies
- Extensive kernel-shared tree/search/backref/transaction helpers.
- Shared-mode utilities (`mode-common.*`) for imode repair, csum probing, orphan/super/device fixes.
- Feature and runtime gates: `opt_check_repair`, incompat bits (`EXTENDED_IREF`, `SKINNY_METADATA`, `MIXED_GROUPS`), strict chunk-alignment env var.

## Integration Role
Primary low-RAM checker implementation that links fs-tree semantic checks to extent/chunk/device structural checks and updates global accounting counters consumed by final health verdicts.

## Risks
- Repair mode performs frequent COW mutations; stale paths are a major correctness hazard (the code repeatedly re-searches to mitigate this).
- Error bitmap composition mixes fatal and non-fatal classes; callers must treat `FATAL_ERROR` distinctly.
- Some auto-repairs delete refs/items when referencers mismatch; false positives are high impact.
- Shared-leaf/shared-backref paths are complex and feature-dependent, increasing edge-case risk.

## Study Notes
The dominant pattern is: detect issue -> optional targeted repair -> re-seek path -> continue traversal. Understanding this retry model is essential for auditing lowmem behavior.
