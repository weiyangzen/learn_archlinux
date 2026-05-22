# Research: sources/base-system/btrfs-progs/Documentation/ch-subvolume-intro.rst

## Purpose
Introduces subvolumes/snapshots semantics, flags, nesting behavior, mount interactions, inode properties, and performance notes.

## Important symbols/config
- Structural constants: top-level subvolume ID `5`; subvolume root inode `256`; empty nested-snapshot stub inode `2`.
- Flags/properties: `ro` status and `received_uuid` safety constraints for send/receive incrementals.
- Mount selectors: `subvol=` and `subvolid=`; note shared filesystem-wide specific mount options.
- Non-recursive snapshot rule across nested subvolume boundaries.

## Dependencies
- Links to `btrfs-subvolume`, `btrfs-send`, `btrfs-receive`, `btrfs property set`, and rootid inspection.

## Integration role
- Foundation for layout design, rollback strategies, and snapshot policy in all higher-level docs.

## Risks
- Treating snapshots as backups is explicitly incorrect (shared underlying extents).
- Flipping received subvolumes RW can break incremental stream assumptions.
- Nested layouts can surprise users due to non-recursive snapshot behavior.

## Study notes
- Design root layouts around rollback domain boundaries (`/var`, logs, caches, mutable datasets).
- Use `subvolumeid:inode` pair for identity, not inode alone.
- Separate deletion latency planning from creation speed expectations.
