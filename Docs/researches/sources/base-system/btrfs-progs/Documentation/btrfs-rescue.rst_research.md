# Research: sources/base-system/btrfs-progs/Documentation/btrfs-rescue.rst
- Purpose: Catalog of emergency repair utilities for severe mount/check failures.
- Important symbols/config: Rescue subcommands for superblock/chunk/log/space-cache/UUID-tree style recovery tasks and other last-resort metadata interventions.
- Dependencies: Requires direct device access and precise incident diagnosis; many actions are intended for unmounted filesystems.
- Integration role: Break-glass toolbox between forensic inspection and destructive reinitialization.
- Risks: Commands can be irreversible and data-destructive when applied incorrectly; must be preceded by imaging/backup when possible.
- Study notes: Establish strict escalation order: inspect -> image/backup -> non-destructive restore attempts -> targeted rescue write operations.

