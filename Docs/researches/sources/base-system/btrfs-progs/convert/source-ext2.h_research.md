# Research: sources/base-system/btrfs-progs/convert/source-ext2.h

## Purpose
Header for ext2/3/4 conversion backend; provides compatibility shims, ext2-specific constants, and callback context structs.

## Important Symbols / Config
- Guarded by `#if BTRFSCONVERT_EXT2`.
- `INO_OFFSET`: maps ext inode numbers into btrfs objectid namespace.
- e2fsprogs compatibility section:
  - Fallbacks for `EXT2_FLAG_64BITS`, bitmap APIs, cluster helpers.
- XATTR helper macros (`EXT2_XATTR_*`) for inode/block EA walking.
- `struct dir_iterate_data`: ext2 dir traversal callback state.
- `EXT2_ACL_VERSION` ACL constant.

## Dependencies
- `ext2fs`/`e2fsprogs` headers.
- Shared converter API (`convert/source-fs.h`).

## Integration Role
Provides compile-time portability across older/newer e2fsprogs and a stable interface for `source-ext2.c` logic.

## Risks
- Compatibility shims reduce build friction but can hide semantic differences in old library behavior (especially BIGALLOC/64-bit feature handling).

## Study Notes
- Macro comments explain why RO feature handling is strict: used-space accuracy is conversion-critical.
