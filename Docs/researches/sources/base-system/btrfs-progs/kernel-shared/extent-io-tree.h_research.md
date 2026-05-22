# Research: `sources/base-system/btrfs-progs/kernel-shared/extent-io-tree.h`

## Purpose
Defines the extent-state RB-tree abstraction used to track per-range state bits (dirty, locked, delalloc, uptodate, reservation/accounting flags, etc.) and declares APIs for setting/clearing/locking/querying those states.

## Important symbols and config
- Extent state bits enum includes operational and control bits:
  - data/state bits: `EXTENT_DIRTY`, `EXTENT_UPTODATE`, `EXTENT_LOCKED`, `EXTENT_DELALLOC`, `EXTENT_DEFRAG`, etc.
  - control bits: `EXTENT_CLEAR_META_RESV`, `EXTENT_CLEAR_DATA_RESV`, `EXTENT_ADD_INODE_BYTES`, `EXTENT_CLEAR_ALL_BITS`, `EXTENT_NOWAIT`.
- Macros:
  - `EXTENT_DO_ACCOUNTING`, `EXTENT_CTLBITS`, `EXTENT_LOCK_BITS`.
  - device alloc reinterpretations: `CHUNK_ALLOCATED`, `CHUNK_TRIMMED`, `CHUNK_STATE_MASK`.
- Owner categories (`IO_TREE_*`) classify tree usage contexts (inode IO, pinned extents, relocation, device alloc state, etc.).
- Core structs:
  - `struct extent_io_tree` (RB root, fs_info/inode association, owner, spinlock).
  - `struct extent_state` (inclusive range, RB node, waitqueue, refcount, bitfield).
- API surface: lock/unlock, set/clear/convert bits, find/scan helpers, wait semantics, bit counting.

## Dependencies
- Relies on kernel-style RB-tree, waitqueue, refcount, spinlock infrastructure and Btrfs misc types.
- Implementation-coupled with `extent-io-tree.c` behavior around splitting/merging and cached-state lifetimes.

## Integration role
- Shared core for range-state synchronization and writeback/delalloc/reservation workflows.
- Serves both inode-related trees and non-inode trees (e.g., pinned extents or device allocation state).
- Provides generic search/count primitives used by higher layers for scheduling and accounting decisions.

## Risks and caveats
- Inclusive range semantics (`end` inclusive) are easy to misuse in callers.
- Control bits (`EXTENT_CTLBITS`) are not persistent state and must be masked correctly when setting/clearing.
- Locking APIs can block and rely on waitqueue wakeups; misuse can deadlock under incorrect lock ordering.

## Study notes
- Separate “state bits that represent data” from “operation-control bits” when reading call sites.
- Understand owner-specific expectations (`IO_TREE_INODE_FILE_EXTENT` has special lock class behavior in implementation).
- Cross-check with `extent-io-tree.c` for merging/splitting invariants and cached-state refcount management.
