# Research: sources/base-system/btrfs-progs/kernel-lib/rbtree_types.h

## Purpose
Defines base rbtree node/root data structures and root initializer macros.

## Important symbols/config
- `struct rb_node` with packed `__rb_parent_color` plus `rb_left`/`rb_right` children.
- `struct rb_root` containing `rb_node` root pointer.
- `struct rb_root_cached` with `rb_leftmost` cache.
- Initializers: `RB_ROOT`, `RB_ROOT_CACHED`.
- `rb_node` alignment to `sizeof(long)`.

## Dependencies
- No heavy includes; pure type definition header with optional C++ `extern "C"` guards.

## Integration role
Shared type contract for all rbtree APIs (`rbtree.h`, `rbtree.c`, augmentation users).

## Risks
- Parent/color bit-packing relies on alignment assumptions; portability depends on ABI compatibility.
- Direct field manipulation by callers can violate invariants; expected usage is via helper APIs.

## Study notes
This file should remain stable and minimal; changes have wide blast radius across all tree users.
