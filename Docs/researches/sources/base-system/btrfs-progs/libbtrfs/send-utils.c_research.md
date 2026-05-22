# Research: sources/base-system/btrfs-progs/libbtrfs/send-utils.c

## Purpose
Implements helper utilities for send/receive workflows: subvolume ID-to-path resolution, root/subvolume metadata lookup, and UUID-based subvolume search using either UUID tree or compatibility fallback indexes.

## Important Symbols / Config
- Path/root resolution:
- `lookup_path_rootid(...)`, `btrfs_get_root_id_by_sub_path(...)`, `btrfs_subvolid_resolve(...)` and recursive helper `btrfs_subvolid_resolve_sub(...)`.
- Root item access:
- `btrfs_read_root_item_raw(...)`, `btrfs_read_root_item(...)` with old-kernel/root-item-size compatibility handling.
- UUID search fast path:
- `btrfs_uuid_tree_lookup_any(...)`, `subvol_uuid_search2(...)`.
- Compatibility fallback (forced by `BTRFS_COMPAT_SEND_NO_UUID_TREE` in current header):
- RB-tree index helpers `tree_insert(...)`, `tree_search(...)`, `subvol_uuid_search_old(...)`, initialization scan `subvol_uuid_search_init(...)`.
- Public wrappers:
- `subvol_uuid_search(...)`, `btrfs_subvolid_resolve(...)`, `subvol_uuid_search_init(...)`, `subvol_uuid_search_finit(...)`.

## Dependencies
- `ctree.h`, `ioctl.h`, `send-utils.h`, `kernel-lib/rbtree.h`.
- Heavily ioctl-driven (`BTRFS_IOC_TREE_SEARCH`, `BTRFS_IOC_INO_LOOKUP`).
- POSIX file ops (`openat`, `close`) and libc allocation/string APIs.

## Integration Role
Provides metadata lookup substrate used by send/receive logic to map UUID/root IDs/paths and obtain transid/uuid lineage context.

## Risks
- Cleanup logic appears inconsistent: `subvol_uuid_search_finit()` early-returns when `!uuid_tree_existed`, which is the same path that builds compatibility RB trees; this suggests potential leak/cleanup inversion risk.
- Extensive ioctl dependence means behavior varies with kernel capabilities and mounted FS state.
- Recursive path resolution must manage bounded buffers carefully (`-EOVERFLOW` paths are present but still easy to misuse by callers).

## Study Notes
- Read this module in two modes:
1. UUID-tree supported path (direct lookup),
2. compatibility fallback (full root scan + RB indexing).
- Verify lifecycle pairing of `subvol_uuid_search_init` and `subvol_uuid_search_finit` in callers.
