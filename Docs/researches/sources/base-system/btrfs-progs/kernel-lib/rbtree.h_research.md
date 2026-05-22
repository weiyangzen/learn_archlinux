# Research: sources/base-system/btrfs-progs/kernel-lib/rbtree.h

## Purpose
Declares rbtree core API and provides inline helpers/macros for linking, searching, insertion convenience, and cached-leftmost handling.

## Important symbols/config
- Core macros: `rb_parent`, `rb_entry`, `RB_EMPTY_ROOT`, `RB_EMPTY_NODE`, `RB_CLEAR_NODE`.
- API declarations: `rb_insert_color`, `rb_erase`, navigation (`rb_next`, `rb_prev`, `rb_first`, `rb_last`), postorder helpers, `rb_replace_node`.
- Inline insertion helpers: `rb_link_node`, `rb_add`, `rb_add_cached`, `rb_find_add`.
- Lookup helpers: `rb_find`, `rb_find_first`, `rb_next_match`, `rb_for_each`.
- Cached tree helpers: `rb_first_cached`, `rb_insert_color_cached`, `rb_erase_cached`, `rb_replace_node_cached`.

## Dependencies
- `kerncompat.h`, `kernel-lib/rbtree_types.h`.
- Pairs with implementations in `rbtree.c` and augmentation in `rbtree_augmented.h`.

## Integration role
Primary include used by callers defining domain-specific ordered trees around embedded `struct rb_node` fields.

## Risks
- Ordering function contracts (`less`/`cmp`) are caller-defined; inconsistent comparators can break tree semantics.
- Macros and inline APIs assume correct embedded-node usage and lifetime discipline.

## Study notes
This header includes both low-level primitives and high-level convenience search/insert helpers, enabling lightweight per-subsystem tree implementations without callback-heavy generic containers.
