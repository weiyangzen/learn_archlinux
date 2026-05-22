# Research: sources/base-system/btrfs-progs/kernel-lib/interval_tree_generic.h

## Purpose
Macro-template for generating interval-tree implementations on top of augmented red-black trees.

## Important symbols/config
- `INTERVAL_TREE_DEFINE(...)`: emits full insert/remove/query/iteration functions for a caller-provided node type.
- Generated helpers include:
  - `_compute_subtree_last`
  - `_insert`, `_remove`
  - `_iter_first`, `_iter_next`
  - internal `_subtree_search`
- Uses augmented field (`ITSUBTREE`) to track max interval endpoint in each subtree.

## Dependencies
- `kernel-lib/rbtree_augmented.h` for augmented rotate/erase/insert hooks.
- Requires caller-provided macros/fields (`ITSTART`, `ITLAST`, embedded `rb_node`).

## Integration role
Provides reusable interval overlap querying without duplicating tree logic for each interval-bearing structure in btrfs-progs.

## Risks
- Heavy macro metaprogramming can obscure type errors and complicate debugging.
- Correctness relies on caller’s interval endpoints and ordering assumptions.
- No internal locking; concurrent mutation/query requires external synchronization.

## Study notes
The overlap test is split into two conditions (`start <= node_last` and `node_start <= last`). Understanding `_subtree_search` invariants is essential for debugging missed matches.
