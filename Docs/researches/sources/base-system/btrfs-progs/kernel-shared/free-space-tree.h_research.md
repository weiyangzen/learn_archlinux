# Research: `sources/base-system/btrfs-progs/kernel-shared/free-space-tree.h`

## Purpose
Declares free-space-tree constants and external interfaces for loading/creating/updating free-space metadata in tree form.

## Important Symbols / Config
- Bitmap constants:
  - `BTRFS_FREE_SPACE_BITMAP_SIZE` (default item payload size)
  - `BTRFS_FREE_SPACE_BITMAP_BITS`
- API surface includes threshold setup, add/remove range operations, block-group population/removal helpers, and create/clear/load entry points.

## Dependencies
- Minimal header dependencies (`kerncompat`, `bitops`) with forward declarations for fs/block-group/trans handles.

## Integration Role
- Public contract used by extent/block-group management code (`extent-tree.c`) and mount-time load paths.

## Risks
- Consumers must honor that last bitmap item in a block group may be truncated; assumptions of fixed-size bitmaps are invalid.

## Study Notes
- The header reflects a dual representation model that is implemented in `free-space-tree.c` via hysteresis thresholds.
