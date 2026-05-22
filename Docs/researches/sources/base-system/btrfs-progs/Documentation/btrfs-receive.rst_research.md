# Research: sources/base-system/btrfs-progs/Documentation/btrfs-receive.rst
- Purpose: Documents receive-side ingestion of Btrfs send streams into target subvolumes/filesystems.
- Important symbols/config: Stream input handling (`stdin`/file), destination scoping, optional dump/debug modes, and end-command handling.
- Dependencies: Pairs with `btrfs send` stream format compatibility and destination filesystem feature support.
- Integration role: Core replication/backup restore primitive for snapshot transfer workflows.
- Risks: Receiving into incorrect paths or with mismatched expectations can create layout drift; stream trust boundary matters for automation security.
- Study notes: Keep send/receive version compatibility and readonly snapshot discipline explicit in runbooks.
