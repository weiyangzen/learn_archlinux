# Group Research Trace: group-000871-a30407bf47c9

## Scope Summary
This group covers `btrfs-progs/convert` internals for in-place conversion to btrfs from ext2/3/4 and reiserfs. The set includes build wiring (`Makefile`), shared conversion contracts/helpers (`common.h`, `source-fs.*`), backend-specific adapters (`source-ext2.*`, `source-reiserfs.*`), bootstrap/extent core logic (`common.c`), and the command orchestrator (`main.c`) with rollback support.

## Cross-File Integration Highlights
- `main.c` orchestrates pipeline and delegates source-specific operations through `struct btrfs_convert_operations` from `source-fs.h`.
- `common.c` creates temporary btrfs metadata/chunk scaffolding and inserts converted extents.
- `source-fs.c` bridges backend block iterators to btrfs extent insertion, handling reserved-range boundaries and convert-image remapping.
- `source-ext2.c` and `source-reiserfs.c` implement source traversal, inode/data/xattr migration, and format-specific ACL/xattr translations.

## Primary Risk Themes
- Correct handling of reserved btrfs superblock ranges during convert and rollback.
- Strict alignment/key ordering invariants when hand-building early tree structures.
- Partial-conversion failure window after temporary super migration.
- Backend fidelity tradeoffs (skipping oversized/corrupted xattrs; compatibility differences in source libs).

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/convert/Makefile_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/convert/common.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/convert/common.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/convert/main.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/convert/source-ext2.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/convert/source-ext2.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/convert/source-fs.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/convert/source-fs.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/convert/source-reiserfs.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/convert/source-reiserfs.h_research.md`
