# Research: sources/base-system/btrfs-progs/kernel-shared/transaction.h

## Purpose
Declares transaction state model, transaction/handle structures, flags, and transaction lifecycle APIs for kernel-shared userspace implementation.

## Important Symbols / Config
- State machine: `enum btrfs_trans_state` (`RUNNING` .. `COMPLETED`).
- Transaction flags and bits:
  - `BTRFS_TRANS_HAVE_FREE_BGS`, `BTRFS_TRANS_DIRTY_BG_RUN`, `BTRFS_TRANS_CACHE_ENOSPC`
  - start/join mode bits (`TRANS_START`, `TRANS_JOIN`, etc.) via `ENUM_BIT`.
- Core structs:
  - `struct btrfs_transaction` (writer counts, state, dirty sets, delayed refs, wait queues, bg lists)
  - `struct btrfs_trans_handle` (current trans metadata reservation/dirty refs info)
  - `struct btrfs_pending_snapshot`
- Abort helper macro: `TRANS_ABORTED(trans)`.
- API declarations:
  - start/join/attach/end/commit/throttle/wait
  - delayed refs and dropped roots integration helpers
  - init/exit hooks and internal commit helpers.

## Dependencies
- `delayed-ref.h`, `extent-io-tree.h`, `misc.h`, list and compatibility primitives.

## Integration Role
Defines the contract shared by transaction engine (`transaction.c`) and tree/block-group/root code performing metadata mutation and commit orchestration.

## Risks
- Header presents broad kernel-derived surface; many paths are simplified in userspace implementation, so caller assumptions from kernel may not hold.
- Complex lists and counters require strict lifecycle discipline to avoid leaks/stale pointers.

## Study Notes
- Comments document locking/consistency expectations around dirty block group IO lists.
- Includes APIs not fully implemented in this userspace subset; useful to track during porting.
