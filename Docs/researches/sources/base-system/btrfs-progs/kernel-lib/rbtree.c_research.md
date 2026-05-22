# Research: sources/base-system/btrfs-progs/kernel-lib/rbtree.c

## Purpose
Provides userspace implementation of Linux red-black tree core algorithms: insert balancing, erase balancing, traversal, replacement, and postorder iteration.

## Important symbols/config
- Core balancing internals:
  - `__rb_insert(...)`
  - `____rb_erase_color(...)`
  - `__rb_rotate_set_parents(...)`
- Public operations:
  - `rb_insert_color`, `rb_erase`
  - `rb_first`, `rb_last`, `rb_next`, `rb_prev`
  - `rb_replace_node`
  - `rb_first_postorder`, `rb_next_postorder`
  - `__rb_insert_augmented` for augmented trees.
- Uses `WRITE_ONCE` in structural updates to support lockless traversal safety properties.

## Dependencies
- `kernel-lib/rbtree_types.h`, `kernel-lib/rbtree.h`, `kernel-lib/rbtree_augmented.h`, `kerncompat.h`.

## Integration role
Central ordered-container primitive for btrfs-progs components that need O(log n) insertion/lookup and in-order traversal; also underpins interval-tree augmentation.

## Risks
- Lockless traversal guarantees are limited (can miss nodes during rotation, though should not loop).
- Misuse of parent/color bit packing or direct node mutation outside API can corrupt invariants.
- Algorithm complexity makes edge-case regressions possible if modified without strong tests.

## Study notes
Most complexity is concentrated in insertion/erase case handling. Keep augmented and non-augmented paths behaviorally aligned when changing balancing code.
