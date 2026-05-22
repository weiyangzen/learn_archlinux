# Research: sources/base-system/btrfs-progs/Documentation/btrfs-subvolume.rst
- Purpose: Comprehensive guide to subvolume lifecycle management: create/delete/list/snapshot/default/show/sync operations.
- Important symbols/config: Read-only snapshots, default subvolume ID handling, generation-based listing, and subvolume path/ID resolution semantics.
- Dependencies: Mounted filesystem, root privileges for management operations, and interaction with qgroups/send/receive.
- Integration role: Namespace and snapshot control plane for most Btrfs operational patterns (backups, rollbacks, tenant isolation).
- Risks: Deletion/default changes can impact boot paths and automation assumptions; snapshot sprawl affects space accounting and performance.
- Study notes: Standardize subvolume layout conventions early to reduce long-term complexity in replication and quota policies.

