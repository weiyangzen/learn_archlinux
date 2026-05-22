# Research: sources/base-system/btrfs-progs/cmds/inspect-dump-tree.c

## Purpose
Implements `btrfs inspect-internal dump-tree`, a deep tree-structure dump utility with multiple filtering/traversal modes.

## Important Symbols / Config
- Traversal helpers:
  - `print_extents` recursively prints extent tree blocks.
  - `dump_add_tree_block`, `dump_print_tree_blocks` for explicit `--block` mode with dedup and validation.
  - `check_metadata_logical` validates logical address maps to metadata chunk.
- Opening policy:
  - uses `OPEN_CTREE_PARTIAL | OPEN_CTREE_NO_BLOCK_GROUPS | OPEN_CTREE_SKIP_LEAF_ITEM_CHECKS` to maximize recoverability on damaged fs.
- CLI filters/options:
  - scope filters: `--extents`, `--device`, `--roots`, `--backups`, `--uuid`, `--tree`, `--block`
  - traversal/output: `--follow`, `--bfs`, `--dfs`, `--hide-names`, `--csum-headers`, `--csum-items`, `--noscan`.
- Root iteration:
  - scans `ROOT_ITEM_KEY`s and dispatches by well-known objectids.

## Dependencies
- ctree/disk-io/print-tree/extents/tree-checker helpers
- device scan and tree-id parse utilities.

## Integration Role
Primary structural dump tool for debugging, corruption triage, and internal analysis.

## Risks / Edge Cases
- Intentionally bypasses stricter checks; may print partial/inconsistent data.
- Manual block mode requires correct logical metadata addresses.
- Can leak sensitive metadata (filenames/xattrs) unless `--hide-names` is used.

## Study Notes
- Strong example of “best-effort” diagnostics design in btrfs-progs.
- `--tree` handling includes special trees not reachable through normal root-item scans.
