# Research: sources/base-system/btrfs-progs/common/root-tree-utils.c

- Purpose: Root/subvolume tree construction and linkage helpers plus UUID-tree rebuild logic.
- Important symbols/config: `btrfs_make_root_dir`, `btrfs_make_subvolume`, `btrfs_link_subvolume`, `btrfs_rebuild_uuid_tree`; internal rescanners `rescan_subvol_uuid`, `rescan_uuid_tree`.
- Dependencies: btrfs transaction/root/uuid-tree kernel-shared APIs, time/uuid libs, message/error utilities.
- Integration role: Implements metadata operations needed by tools creating/linking subvolumes and repairing/regenerating UUID trees.
- Risks: Transactional metadata mutation is high impact; failures trigger abort paths, and incorrect ref/root updates could break subvolume topology.
- Study notes: UUID rebuild logic handles missing UUIDs by generating replacements and reinserting subvolume/received UUID references.
