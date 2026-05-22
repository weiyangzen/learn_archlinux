# Group Research Trace: group-000881-b567238def3c

## Scope Summary
Worker slot `3` processed two Btrfs UAPI headers under `sources/base-system/btrfs-progs/kernel-shared/uapi/`.

- `btrfs.h`: userspace ioctl ABI surface (commands, argument structs, flags, compat layouts).
- `btrfs_tree.h`: on-disk tree/item format schema and key/objectid namespaces.

Together they define transport (`ioctl`) and metadata semantics (tree/disk structures) for Btrfs userspace tooling integration.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/uapi/btrfs.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/uapi/btrfs_tree.h_research.md`

## Notes
- All manifest files were read fully from local workspace.
- No non-research files were modified.
