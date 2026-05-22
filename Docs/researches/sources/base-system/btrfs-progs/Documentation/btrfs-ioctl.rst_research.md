# Research: sources/base-system/btrfs-progs/Documentation/btrfs-ioctl.rst
- Purpose: API documentation for Btrfs ioctl interfaces used by userspace tools to query/modify filesystem state via kernel UAPI.
- Important symbols/config: Covers `BTRFS_IOC_*` operations and associated structs (filesystem info, device info, search keys/results, subvolume/snapshot, clone/dedupe, quota/feature controls).
- Dependencies: Hard dependency on Linux kernel headers/UAPI compatibility and correct struct packing/field interpretation in userspace.
- Integration role: Contract layer between btrfs-progs and kernel implementation; critical for tool correctness, compatibility, and scripting bindings.
- Risks: Ioctl misuse can trigger destructive operations; version skew between kernel and userspace can create partial feature behavior or unsupported fields.
- Study notes: Treat this as the definitive low-level behavior map when auditing tooling changes or diagnosing command-level regressions.

