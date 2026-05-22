# Group Research: group-000883-8cbd8537f7fb

## Scope summary
This group covers the `libbtrfsutil` core C API surface and implementation files for filesystem sync, subvolume/qgroup operations, exported ABI metadata, and foundational UAPI/tree schema headers.

## Key architectural takeaways
- `btrfsutil.h` defines a stable public API with alias-preserved symbol evolution.
- `subvolume.c` is the primary behavior engine and includes privilege-aware fallback logic for older/newer kernels.
- `btrfs.h` and `btrfs_tree.h` are critical schema dependencies for ioctl payloads and raw tree-search parsing.
- `libbtrfsutil.sym` is the ABI guardrail and must be updated for any exported API change.
- `README.md` + `COPYING` define operational and legal boundaries (ioctl-only model, LGPL distribution terms).

## Per-file research docs written
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/COPYING_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/README.md_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/btrfs.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/btrfs_tree.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/btrfsutil.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/btrfsutil_internal.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/errors.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/filesystem.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/libbtrfsutil.pc.in_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/libbtrfsutil.sym_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/qgroup.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/stubs.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/stubs.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/libbtrfsutil/subvolume.c_research.md`
