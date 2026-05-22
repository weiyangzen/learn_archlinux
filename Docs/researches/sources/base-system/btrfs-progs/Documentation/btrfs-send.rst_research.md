# Research: sources/base-system/btrfs-progs/Documentation/btrfs-send.rst
- Purpose: Snapshot stream export command for replication/backup (`btrfs send`).
- Important symbols/config: Full/incremental send controls, parent/clone snapshot references, output file/stdout stream options, and readonly snapshot assumptions.
- Dependencies: Requires snapshot topology discipline and compatible receive-side interpretation.
- Integration role: Core primitive for space-efficient snapshot replication pipelines and DR workflows.
- Risks: Incorrect parent selection breaks incremental chain efficiency/correctness; sending mutable subvolumes violates expected consistency model.
- Study notes: Maintain explicit snapshot lineage metadata and test periodic full-stream restores, not only incremental transfers.

