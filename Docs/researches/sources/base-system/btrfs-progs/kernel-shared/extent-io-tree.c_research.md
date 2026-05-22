# Research: `sources/base-system/btrfs-progs/kernel-shared/extent-io-tree.c`

## Purpose
Implements the extent-state RB-tree engine: range insertion/splitting/merging, state-bit transitions, lock/wait mechanics, range queries, and accounting-aware mutations for Btrfs extent I/O state tracking.

## Important symbols and flow
- Initialization and lifecycle:
  - `extent_io_tree_init()` initializes tree and lazy-inits `extent_state_cache`.
  - `extent_io_tree_release()` drains RB-tree and frees states.
  - `extent_state_init_cachep()` / `extent_state_free_cachep()` manage slab cache.
- State object lifecycle:
  - `alloc_extent_state*()`, `free_extent_state()` with refcount discipline.
  - Optional leak tracking under `CONFIG_BTRFS_DEBUG`.
- Core tree mechanics:
  - search helpers (`tree_search_for_insert`, `tree_search_prev_next`, `tree_search`).
  - mutation helpers (`merge_state`, `split_state`, `insert_state`, `insert_state_fast`, `set_state_bits`, `clear_state_bit`).
- Public mutation APIs:
  - `__set_extent_bit()` / `set_extent_bit()`
  - `__clear_extent_bit()`
  - `convert_extent_bit()`
  - `lock_extent()`, `try_lock_extent()`, `wait_extent_bit()`
- Query APIs:
  - `find_first_extent_bit`, `find_contiguous_extent_bit`, `find_first_clear_extent_bit`
  - `btrfs_find_delalloc_range`, `count_range_bits`, `test_range_bit`
  - recording variants: `set_record_extent_bits`, `clear_record_extent_bits`
- Local adaptation notes in file:
  - `extent_changeset` local definition and cache lazy-init comments marked as “MODIFIED”.

## Dependencies
- Uses tracepoints (`kernel-lib/trace.h`), Btrfs messaging, ulist, misc helpers, and inode-delalloc hooks.
- Coupled with inode-level helpers such as `btrfs_set/clear/split/merge_delalloc_extent()` where inode context exists.

## Integration role
- Acts as concurrency-safe state coordinator for byte-range metadata across many Btrfs subsystems.
- Provides the lock-bit protocol (`EXTENT_LOCKED` wait/retry) used to serialize overlapping range operations.
- Supports both accounting-sensitive operations and pure state transitions with minimal caller duplication.

## Risks and caveats
- Correctness depends on strict refcount + RB-node membership invariants; cache-state misuse can create stale-pointer bugs.
- Set/clear operations may split and merge repeatedly; callers must not assume stable state node identities.
- `__set_extent_bit()`/`__clear_extent_bit()` can drop/reacquire tree lock and reschedule, so external assumptions about atomic traversal are invalid.
- Panic path (`extent_io_tree_panic`) indicates this code expects no concurrent unsynchronized tree mutation.

## Study notes
- Read `__set_extent_bit()` and `__clear_extent_bit()` side-by-side; they encode most invariants and edge-case handling.
- Understand exclusive-bit behavior (currently lock-bit conflict path with `-EEXIST`) and retry logic in `lock_extent()`.
- Track where control bits are masked (`EXTENT_CTLBITS`) versus persisted in `state->state`.
