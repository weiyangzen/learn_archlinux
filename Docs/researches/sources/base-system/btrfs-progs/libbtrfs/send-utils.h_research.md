# Research: sources/base-system/btrfs-progs/libbtrfs/send-utils.h

## Purpose
Declares send-related subvolume lookup utility types and APIs (UUID/root/path based discovery and subvol ID path resolution).

## Important Symbols / Config
- `BTRFS_COMPAT_SEND_NO_UUID_TREE 1`: enables compatibility code paths for older kernels lacking UUID tree support.
- `enum subvol_search_type`: search dimensions (`root_id`, `uuid`, `received_uuid`, `path`).
- `struct subvol_info`: resolved metadata bundle (IDs, uuids, transids, path; plus RB nodes in compat mode).
- `struct subvol_uuid_search`: search context with mount fd and optional RB indexes.
- API declarations:
- `subvol_uuid_search_init(...)`
- `subvol_uuid_search(...)`
- `btrfs_subvolid_resolve(...)`

## Dependencies
- `kerncompat.h`, `ctree.h`, and RB-tree type header.
- C++ linkage guards for mixed-language consumers.

## Integration Role
Public-facing contract for metadata search services consumed by send/receive support logic and potentially external tools via libbtrfs symbols.

## Risks
- Header does not declare `subvol_uuid_search_finit(...)` despite implementation presence, which can lead to inconsistent cleanup usage.
- Compile-time forced compatibility flag may include legacy paths even on newer systems, increasing maintenance surface.

## Study Notes
- Pair with `send-utils.c` to understand exact error semantics (`NULL` vs `ERR_PTR` internally) and ownership rules (`subvol_info` allocation/free responsibility).
