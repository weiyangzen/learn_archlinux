# Research: sources/base-system/btrfs-progs/kernel-shared/tree-checker.h

## Purpose
Declares tree block validation interfaces and parent-check context for leaf/node/chunk integrity verification.

## Important Symbols / Config
- `struct btrfs_tree_parent_check`:
  - expected owner/transid/first-key/level context for tree block parentness checks.
- `enum btrfs_tree_block_status`:
  - detailed outcomes (`CLEAN`, bad key order, invalid offsets/item/owner/level, etc.).
- Validation APIs:
  - detailed status: `__btrfs_check_leaf`, `__btrfs_check_node`
  - errno-return wrappers: `btrfs_check_leaf`, `btrfs_check_node`
  - chunk/owner/level-key checks: `btrfs_check_chunk_valid`, `btrfs_check_eb_owner`, `btrfs_verify_level_key`.

## Dependencies
- `kerncompat.h`, `stdbool.h`, `uapi/btrfs_tree.h`.

## Integration Role
Public checker interface consumed by tree read/disk IO paths and debug/reporting flows; supports both strict corruption handling and richer status reporting in progs.

## Risks
- Validation policy changes can alter mount/open acceptance behavior and must remain conservative.

## Study Notes
- Header explicitly exports detailed status enum for btrfs-progs-specific needs.
