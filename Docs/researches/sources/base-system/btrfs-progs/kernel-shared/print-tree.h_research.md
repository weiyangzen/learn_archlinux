# Research: sources/base-system/btrfs-progs/kernel-shared/print-tree.h

## Purpose
Declares tree/superblock introspection and pretty-print APIs used by debugging and inspection tools.

## Important Symbols / Config
- Print traversal mode flags:
  - `BTRFS_PRINT_TREE_DFS`, `BTRFS_PRINT_TREE_BFS`, `BTRFS_PRINT_TREE_FOLLOW`
  - checksum output modes: `BTRFS_PRINT_TREE_CSUM_HEADERS`, `BTRFS_PRINT_TREE_CSUM_ITEMS`
  - default: `BTRFS_PRINT_TREE_DEFAULT` (BFS)
- APIs:
  - `btrfs_print_tree`, `__btrfs_print_leaf`, inline `btrfs_print_leaf`
  - key/object/chunk/extent/superblock printers: `btrfs_print_key`, `print_chunk_item`, `print_extent_item`, `print_objectid`, `print_key_type`, `btrfs_print_superblock`

## Dependencies
- `kerncompat.h`, `stdio.h`.
- Forward declarations for tree/chunk/superblock structures.

## Integration Role
Public interface for `print-tree.c`; consumed by validation/error code and user-facing utilities to dump metadata structures in readable form.

## Risks
- Printing APIs can expose raw metadata and names; caller controls privacy via fs flags (handled in implementation).

## Study Notes
- Header intentionally minimal and stable; behavior complexity lives in `print-tree.c`.
