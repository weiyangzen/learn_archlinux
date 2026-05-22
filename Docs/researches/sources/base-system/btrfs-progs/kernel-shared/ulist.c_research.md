# Research: sources/base-system/btrfs-progs/kernel-shared/ulist.c

## Purpose
Implements `ulist` operations with linked-list iteration and rbtree-backed uniqueness checks.

## Important Symbols / Config
- Lifecycle implementations:
  - `ulist_init`, `ulist_release`, `ulist_reinit`, `ulist_alloc`, `ulist_prealloc`, `ulist_free`.
- Internal helpers:
  - `ulist_rbtree_search`, `ulist_rbtree_insert`, `ulist_rbtree_erase`.
- Public operations:
  - `ulist_add` delegates to `ulist_add_merge`
  - `ulist_add_merge` inserts unique value and optionally returns existing aux
  - `ulist_del` deletes only when both `val` and `aux` match
  - `ulist_next` iterator progression.

## Dependencies
- `rbtree` primitives, `messages.h` for `ASSERT`, `kerncompat` alloc/free.

## Integration Role
Concrete set-like container for many Btrfs walk/use cases where uniqueness and incremental discovery are needed with low overhead and deterministic memory ownership.

## Risks
- `ASSERT(!ret)` assumes no rbtree insert race/logic inconsistency; under violation may hard-fail.
- `nnodes` consistency depends on all removals going through helper erase path.

## Study Notes
- Supports one preallocated node (`prealloc`) to reduce allocation failures in critical loops.
- `ulist_del` returns `1` for not-found/mismatch rather than negative errno.
