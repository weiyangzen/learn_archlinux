# Research: sources/base-system/btrfs-progs/kernel-shared/transaction.c

## Purpose
Implements simplified userspace transaction engine for btrfs-progs: start, abort cleanup, commit orchestration, dirty buffer writeback, and root update integration.

## Important Symbols / Config
- Reservation strategy:
  - `calc_insert_metadata_size` estimates metadata bytes (`nodesize * max_level * items * 2`).
  - `meta_has_enough_space` checks metadata/system space info with exclusions for temporary fs and extent-tree rebuild.
- Transaction creation: `alloc_trans_handle`, `btrfs_start_transaction`.
- Commit internals:
  - `commit_tree_roots`, `update_cowonly_root`
  - dirty buffer writer `__commit_transaction`
  - top-level `btrfs_commit_transaction`
- Abort/cleanup:
  - `btrfs_abort_transaction` sets `transaction_aborted`
  - `btrfs_cleanup_aborted_transaction` clears dirty buffers, delayed refs, handle.

## Dependencies
- Delayed refs, chunk allocator, dirty block group flushing, extent buffer cache, superblock write path.
- Uses many helpers from `disk-io`, `ctree`, `locking`, `accessors`, messages.

## Integration Role
Central mutation boundary in userspace tools. Ensures tree/root updates, delayed refs, block-group writes, dirty buffer IO, and super commit happen in valid order.

## Risks
- Strong assumption: single-threaded model; no transaction join/reclaim complexity from kernel.
- Several error paths rely on correct cleanup sequencing to prevent leaked dirty state.
- Metadata reservation is heuristic and bounded (`>1G` rejected), which may constrain unusual workloads.

## Study Notes
- If free metadata is insufficient, code allocates chunk and commits an intermediate transaction before retrying.
- `root->commit_root` lifecycle is explicit and easy to misuse by callers if transaction protocol is violated.
