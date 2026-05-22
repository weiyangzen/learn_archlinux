# Research: sources/base-system/btrfs-progs/check/mode-original.h

## Purpose
Defines data structures and error namespaces for the original (non-lowmem) checker mode, which builds richer in-memory graphs for backref and inode/root consistency analysis.

## Important Symbols/Config
- Backref model:
  - `extent_backref`, `data_backref`, `tree_backref` (RB-tree/list based).
- Extent model:
  - `extent_record` with ref counters, generation fields, metadata flags, duplicate tracking, and backref trees.
- Inode/root relationship models:
  - `inode_backref`, `inode_record`, `root_backref`, `root_record`, `root_item_record`.
- Auxiliary traversal/cache structs:
  - `shared_node`, `walk_control`, `ptr_node`, `bad_item`, `extent_entry`, `root_item_info`.
- Error spaces:
  - `REF_ERR_*` for inode/root reference mismatches.
  - `I_ERR_*` for inode/file-extent/data-integrity mismatches.

## Dependencies
- `rbtree`, `list`, `extent-cache`, and Btrfs UAPI key/item definitions.

## Integration Role
Schema contract for original-mode checker internals; enables graph-oriented validation that complements the incremental lowmem approach.

## Risks
- Dense bitfields and many mutable state flags increase maintenance and debugging complexity.
- Multi-container ownership (lists + RB trees) requires strict lifetime discipline.

## Study Notes
Even without `mode-original.c` in this manifest, this header reveals the original checker’s design emphasis: comprehensive in-memory relation tracking over lowmem streaming checks.
