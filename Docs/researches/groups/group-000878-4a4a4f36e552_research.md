# Group Research Trace: `group-000878-4a4a4f36e552`

## Scope Summary
This group covers core `btrfs-progs` kernel-shared storage metadata internals for extent/block-group accounting, extent buffer I/O, free-space metadata (cache/tree), file extent + csum item manipulation, and inode/backref operations.

## Cross-File Integration Notes
- `extent-tree.c` is the allocator/refcount center and integrates with:
  - `extent_io.*` for metadata buffer and disk I/O primitives.
  - `free-space-cache.*` and `free-space-tree.*` for free-space state maintenance.
  - `file-item.*` for checksum deletions during extent frees.
  - `inode-item.c` / `inode.c` indirectly through metadata mutations that generate delayed refs and extent operations.
- `free-space-cache.c` (legacy cache) and `free-space-tree.c` (modern tree) represent two free-space persistence models that converge into block-group free-space control.
- `locking.c` is a userspace lock shim supporting shared kernel-derived callsites.

## Per-File Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/extent-tree.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/extent_io.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/extent_io.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/file-item.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/file-item.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/file.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/free-space-cache.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/free-space-cache.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/free-space-tree.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/free-space-tree.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/inode-item.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/inode.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/locking.c_research.md`
