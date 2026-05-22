# Research: sources/base-system/btrfs-progs/kernel-shared/ulist.h

## Purpose
Declares `ulist`: a unique `u64` collection with optional auxiliary value, supporting insertion/deletion and iteration.

## Important Symbols / Config
- Core types:
  - `struct ulist_node` (`val`, `aux`, list + rb linkage)
  - `struct ulist` (`nnodes`, list head, rb root, one-node prealloc cache)
  - `struct ulist_iterator`
- API:
  - lifecycle: `ulist_init/reinit/release/alloc/prealloc/free`
  - mutators: `ulist_add`, `ulist_add_merge`, `ulist_del`
  - iterator: `ulist_next`, `ULIST_ITER_INIT`
  - pointer helper: `ulist_add_merge_ptr` (32/64-bit-safe cast handling)

## Dependencies
- `kerncompat.h`, `rbtree_types.h`, `list.h`, `stddef.h`.

## Integration Role
Used by traversal algorithms (graph/tree enumeration, dedup-visit patterns) where recursion is undesirable and duplicate suppression is required.

## Risks
- Caller-provided synchronization is required; API is not internally thread-safe.
- Iteration order is intentionally unspecified.

## Study Notes
- Design supports adding while iterating; new items are guaranteed to appear in the same enumeration pass.
