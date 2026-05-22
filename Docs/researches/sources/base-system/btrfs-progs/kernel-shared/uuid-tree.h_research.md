# Research: sources/base-system/btrfs-progs/kernel-shared/uuid-tree.h

## Purpose
Declares interfaces for UUID tree lookups and mutation for mounted and unmounted filesystem workflows.

## Important Symbols / Config
- Mounted lookup APIs:
  - `btrfs_lookup_uuid_subvol_item`
  - `btrfs_lookup_uuid_received_subvol_item`
- Unmounted transaction APIs:
  - `btrfs_uuid_tree_remove`
  - `btrfs_uuid_tree_add`
  - key converter: `btrfs_uuid_to_key`

## Dependencies
- `kerncompat.h`, forward decls for `btrfs_key` and `btrfs_trans_handle`.

## Integration Role
Serves as public surface for mapping UUIDs to subvolume IDs and maintaining UUID tree entries during metadata updates.

## Risks
- API consumers must supply correct key type (`SUBVOL` vs `RECEIVED_SUBVOL`) and transactional context.

## Study Notes
- Header separates mounted ioctl-style lookup from offline-tree mutation routines.
