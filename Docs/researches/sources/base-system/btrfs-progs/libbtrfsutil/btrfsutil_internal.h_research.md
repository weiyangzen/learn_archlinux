# Research: sources/base-system/btrfs-progs/libbtrfsutil/btrfsutil_internal.h

## Purpose
Internal helper header shared across library implementation files: visibility/alias attributes, endian/unaligned access helpers, and errno-preserving close macro.

## Important symbols/config
- `PUBLIC` visibility attribute and `LIBBTRFSUTIL_ALIAS` alias attribute.
- `SAVE_ERRNO_AND_CLOSE(fd)` ensures cleanup without clobbering original error state.
- Packed unaligned wrappers and helpers: `get_unaligned_le16/32/64`.
- Search-header accessors (`btrfs_search_header_*`) for potentially unaligned ioctl buffer data.

## Dependencies
- Depends on `btrfsutil.h`, `btrfs.h`, `btrfs_tree.h`, asm byteorder definitions.
- Used by all C implementation modules in this directory.

## Integration role
- Central safety layer for parsing raw ioctl buffers and maintaining consistent symbol visibility.
- Minimizes duplicated endian/alignment logic in callers like `subvolume.c`.

## Risks
- Typo in internal struct name (`__unagligned_*`) is harmless but maintenance-noisy.
- Any incorrect unaligned accessor behavior would corrupt all search-buffer parsing.

## Study notes
- Keep this header small and deterministic; it is foundational for low-level correctness.
