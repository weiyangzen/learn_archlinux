# Research: sources/base-system/btrfs-progs/kernel-lib/rbtree_augmented.h

## Purpose
Adds augmented-data support for rbtrees, allowing subtree metadata maintenance across insert/erase/rotation.

## Important symbols/config
- `struct rb_augment_callbacks` with `propagate`, `copy`, `rotate` hooks.
- Public insertion wrappers: `rb_insert_augmented`, `rb_insert_augmented_cached`.
- Macro generator: `RB_DECLARE_CALLBACKS(...)` to create strongly-typed augmentation callback sets.
- Internal erase logic:
  - `__rb_erase_augmented`
  - `rb_erase_augmented`
  - `rb_erase_augmented_cached`
- Defines color/parent bit helpers (`RB_RED`, `RB_BLACK`, `rb_set_parent_color`, etc.).

## Dependencies
- `kernel-lib/rbtree.h` and underlying `rbtree.c` exported internals (`__rb_insert_augmented`, `__rb_erase_color`).

## Integration role
Enables higher-level data structures (notably interval trees) to keep derived subtree values coherent with O(log n) updates.

## Risks
- Marked mostly as implementation detail; direct dependence on internals may be brittle across syncs.
- Incorrect callback logic can silently corrupt augmented metadata while tree shape stays valid.

## Study notes
When debugging augmented structures, verify callback `propagate/copy/rotate` semantics first; core tree balancing is shared and usually not the root cause.
