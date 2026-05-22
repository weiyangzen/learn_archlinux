# Research: sources/base-system/btrfs-progs/Documentation/btrfs-filesystem.rst
- Purpose: Reference for the `btrfs filesystem` command family used for filesystem-level inspection and maintenance (capacity, usage, label, resize, sync, defrag-related workflows).
- Important symbols/config: Subcommands like `df`, `du`, `show`, `usage`, `label`, `resize`, `sync`, and UUID display semantics; options controlling raw vs human-readable units and scope by mountpoint/device.
- Dependencies: Requires mounted Btrfs filesystems, btrfs-progs userspace tooling, and kernel-exposed FS metadata/chunk accounting.
- Integration role: Operational entry point for day-2 storage work; commonly paired with `btrfs device`, `btrfs balance`, and `btrfs scrub` for capacity changes and health verification.
- Risks: Misreading allocated-vs-used metrics can cause incorrect capacity assumptions; online resize and label updates on production systems need clear change windows.
- Study notes: Keep a mental model of logical/physical/chunk accounting differences; this page is foundational for interpreting space behavior before balance or device actions.

