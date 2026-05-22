# Research: sources/base-system/btrfs-progs/common/tree-search.h

## Purpose
Defines a compatibility wrapper for Btrfs tree-search ioctl argument handling across v1 and v2 interfaces.

## Important Symbols/Config
- `BTRFS_TREE_SEARCH_V2_BUF_SIZE` fixed at `65536` bytes for v2 payload room.
- `struct btrfs_tree_search_args`: includes `use_v2` selector and union containing v1 args, v2 args, or raw filler buffer sized for v2 + data.
- `btrfs_tree_search_ioctl(int fd, struct btrfs_tree_search_args *sa)`: external function contract.
- Inline helpers:
- `btrfs_tree_search_sk(...)` returns search key pointer (same offset in v1/v2).
- `btrfs_tree_search_data(...)` resolves data buffer base based on `use_v2`.

## Dependencies
- Kernel UAPI types from `kernel-shared/uapi/btrfs.h`.
- `kerncompat.h` and `<stdbool.h>`.

## Integration Role
Centralizes ioctl structure shape and buffer access logic so callers can issue tree searches without duplicating v1/v2 branching.

## Risks
- Fixed v2 buffer size may be insufficient for some large result batches, requiring caller loop logic.
- Inline data accessor trusts `offset` bounds; no internal range checks.

## Study Notes
When consuming results, enforce offset and item-length validation before dereferencing data pointers.
