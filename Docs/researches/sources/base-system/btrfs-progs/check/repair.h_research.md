# Research: sources/base-system/btrfs-progs/check/repair.h

## Purpose
Declares repair-mode flags, corruption-record structure, and repair/mark/check helper APIs used across `btrfs-progs` check and related maintenance code.

## Important symbols and configuration
- `extern int opt_check_repair`: global repair-mode switch.
- `struct btrfs_corrupt_block`:
- `cache` (`struct cache_extent`) for extent-cache indexing.
- `key` (`struct btrfs_key`) and `level` to identify corrupted tree block context.
- Function interface groups:
- Corruption tracking: `btrfs_add_corrupt_extent_record()`.
- Block usage/accounting: `btrfs_fix_block_accounting()`, `btrfs_mark_used_tree_blocks()`, `btrfs_mark_used_blocks()`.
- Metadata cleanup: `btrfs_remove_dev_extent()`.
- Tree-block validation: `btrfs_check_block_for_repair()` returning `enum btrfs_tree_block_status`.
- Unsafe key repair helpers: `btrfs_set_item_key_unsafe()`, `btrfs_fixup_low_keys()`.

## Dependencies
- Includes `kerncompat.h`, tree-checker status enum, Btrfs UAPI tree definitions, and extent-cache helpers.
- Forward declarations for fs/tree/path/extent types keep compile dependencies manageable.

## Integration role
- Shared contract between `check/repair.c` implementation and multiple callers (`check/main.c`, `mode-lowmem.c`, utilities, conversion flow).
- Centralizes interfaces that support both analysis (`mark/check`) and mutation (`fix/remove/update`) phases.

## Risks and edge cases
- Exposes intentionally unsafe mutation helpers at header level; callers must enforce invariants.
- API has mixed responsibilities (inspection, accounting, mutation), so call sequencing discipline is required in consumers.

## Study notes
- Header mirrors practical fsck workflow: detect corruption, record affected blocks, recalculate usage, then perform focused repairs.
- `btrfs_tree_block_status` return type makes checker integration explicit and standardized across modes.
