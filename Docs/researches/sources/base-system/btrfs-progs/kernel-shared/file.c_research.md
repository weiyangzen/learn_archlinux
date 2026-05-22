# Research: `sources/base-system/btrfs-progs/kernel-shared/file.c`

## Purpose
Userspace file-extent utility layer: extent-range lookup, conservative hole punching, and logical file reads from extent items.

## Important Symbols / Config
- Extent coverage lookup: `btrfs_get_extent()` returns overlap/not-found with search-slot-compatible path positioning.
- Hole punching: `btrfs_punch_hole()` rejects overlap (`-EEXIST`) rather than in-place trimming.
- File read path: `btrfs_read_file()` supports regular/prealloc/hole/inline extents and returns aligned byte counts.
- Explicit limitations in read path:
  - Compression not supported (`-ENOTTY` on compressed extents).
  - `start/len` must be sectorsize-aligned.

## Dependencies
- Uses tree search helpers, file-item APIs, extent-io disk reads, and inode lookup for NO_HOLES size adjustment.

## Integration Role
- Convenience API used by userspace tooling where kernel inode/dentry infrastructure is absent.

## Risks
- Behavior differs from kernel semantics (`punch_hole` is strict conflict checker here).
- NO_HOLES return-size workaround (`min(rounded isize, len)`) can mask sparse-gap accounting details.
- Compressed extents are hard-fail for read API currently.

## Study Notes
- Read comments in `btrfs_get_extent()` and `btrfs_read_file()`; they describe intentionally simplified userspace tradeoffs.
