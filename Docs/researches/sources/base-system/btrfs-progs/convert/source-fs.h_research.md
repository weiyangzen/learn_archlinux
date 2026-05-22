# Research: sources/base-system/btrfs-progs/convert/source-fs.h

## Purpose
Filesystem-agnostic conversion interface and shared helpers used by source backends.

## Important Symbols / Config
- `CONV_IMAGE_SUBVOL_OBJECTID`: objectid reserved for saved source-image subvolume.
- `btrfs_reserved_ranges[3]`, `intersect_with_reserved(...)`: defines/probes protected bytenr regions (superblock areas).
- `enum` convert flags:
  - `CONVERT_FLAG_DATACSUM`, `INLINE_DATA`, `XATTR`, `COPY_LABEL`, `SET_LABEL`, `COPY_FSID`.
- ACL structures/constants and `ext2_acl_count(...)` helper.
- `struct btrfs_convert_operations`: pluggable backend vtable (`open/read_used_space/copy_inodes/close/check_state`).
- `struct blk_iterate_data`: shared state for mapping source data blocks to btrfs extents.

## Dependencies
- pthread for progress mutex in `task_ctx`.
- btrfs core key/item types and convert common context.

## Integration Role
Core abstraction boundary between generic convert pipeline (`main.c`, `source-fs.c`) and source-specific implementations (`ext2`, `reiserfs`).

## Risks
- API consumers must maintain strict invariants (aligned blocks, objectid ranges, trans/root lifetime). No defensive runtime wrappers here.

## Study Notes
- This header is the best quick map for feature flags and backend responsibilities.
