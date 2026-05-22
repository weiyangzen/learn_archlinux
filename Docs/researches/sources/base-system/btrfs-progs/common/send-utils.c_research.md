# Research: sources/base-system/btrfs-progs/common/send-utils.c

- Purpose: Subvolume identity/path resolution helpers for send workflows.
- Important symbols/config: `subvol_uuid_search`, `btrfs_subvolid_resolve` (recursive parent backref traversal), root-item readers `btrfs_read_root_item[_raw]`, search modes (`by root id/uuid/received uuid/path`).
- Dependencies: tree-search ioctl wrapper, uuid-tree lookup helpers, rootid lookup from filesystem utils, path/open helpers.
- Integration role: Maps between user-visible subvolume paths and internal root/UUID/transid metadata needed for send parent/source selection.
- Risks: Path buffer sizing/recursion depth can fail with `-EOVERFLOW`; ioctl search assumptions must match kernel structures.
- Study notes: Handles legacy/short root-item formats by zeroing newer fields when generation mismatch indicates old-kernel writes.
