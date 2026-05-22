# Research: sources/base-system/btrfs-progs/kernel-shared/print-tree.c

## Purpose
Implements full textual decoding/printing of btrfs metadata structures: leaves, nodes, item payloads, flags, chunk/dev data, checksums, and superblock/backup structures.

## Important symbols/config
- Core entry points: `btrfs_print_tree`, `__btrfs_print_leaf`, `btrfs_print_superblock`.
- Key/object renderers: `btrfs_print_key`, `print_key_type`, `print_objectid`.
- Item-specific printers: inode/dir/extents/root refs/chunk/dev/qgroup/dev-replace/uuid/etc.
- Traversal modes: BFS/DFS/follow handling and sibling-walk helpers (`search_leftmost_tree_block`, `next_sibling_tree_block`, `bfs_print_children`, `dfs_print_children`).
- Feature decoding tables for compat/incompat/super flags and readable flag conversion.
- Conditional behavior: `EXPERIMENTAL`, checksum display flags, `hide_names` support.

## Dependencies
- Broad integration with `ctree`, `disk-io`, `accessors`, `tree-checker`, compression, volumes, string utilities, UUID library.
- Reads raw extent buffer fields extensively via accessor macros.

## Integration role
Primary inspection/debug output engine for metadata analysis tools in this repository. Also used by checker error paths to emit contextual dumps after corruption detection.

## Risks
- Large switch-based decoding surface can drift from on-disk format updates.
- Pointer/size arithmetic is carefully guarded but high-risk; malformed input still stresses path complexity.
- Output correctness is operationally important for incident triage.

## Study notes
- Start from `btrfs_print_tree` flow, then inspect item-type handlers by key type.
- Superblock section doubles as compatibility/feature introspection reference.
