# Research: sources/base-system/btrfs-progs/kernel-shared/uuid-tree.c

## Purpose
Implements UUID tree read/write operations: ioctl-based lookup on mounted filesystems and transactional add/remove against UUID tree root for offline or internal updates.

## Important Symbols / Config
- Key encoding: `btrfs_uuid_to_key` splits 128-bit UUID into key `objectid` + `offset` with type.
- Mounted lookup path:
  - `btrfs_uuid_tree_lookup_any` via `BTRFS_IOC_TREE_SEARCH`.
  - wrappers for subvol/received-subvol lookup.
- Offline/internal lookup/mutation:
  - `btrfs_uuid_tree_lookup` (searches item payload for subid list)
  - `btrfs_uuid_tree_add` (insert or extend item)
  - `btrfs_uuid_tree_remove` (delete subid entry or whole item)
- Data model: each UUID/type key maps to item payload containing one or more `u64` subids.

## Dependencies
- IOCTL ABI headers (`uapi/btrfs.h`), tree/path accessors, transaction API, extent buffer read/write/memmove helpers.
- Logging via `btrfs_warn` and `common/messages` utilities.

## Integration Role
Bridges user-facing UUID queries and internal metadata maintenance needed for subvolume identity bookkeeping.

## Risks
- Mounted lookup treats ioctl failure as not-found (`-ENOENT`) after stderr print; underlying failure detail can be obscured.
- Item-size integrity is critical; malformed non-`u64`-aligned payloads are rejected as illegal.
- Add path assumes duplicate suppression through prior lookup; races are not a concern in single-threaded progs but would matter otherwise.

## Study Notes
- `-EEXIST` from insert is intentionally used to append subid to existing UUID item.
- Removal path compacts payload with `memmove_extent_buffer` and truncates item.
