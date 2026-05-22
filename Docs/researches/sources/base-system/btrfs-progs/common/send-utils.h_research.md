# Research: sources/base-system/btrfs-progs/common/send-utils.h

- Purpose: Declares subvolume search metadata type and lookup/path-resolution APIs.
- Important symbols/config: `enum subvol_search_type`, `struct subvol_info` (uuids + transids + path), `subvol_uuid_search`, `btrfs_subvolid_resolve`.
- Dependencies: btrfs UUID constants and basic types.
- Integration role: Shared API for send command code that needs stable subvolume descriptors.
- Risks: Returned `subvol_info` is heap allocated; caller ownership/freeing discipline is required.
- Study notes: Struct captures both current and received/parent UUIDs to support incremental send graph logic.
