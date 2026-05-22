# Group Research: group-000875-f1c6331e350c

## Scope summary
This group covers `kernel-lib` infrastructure in btrfs-progs: bit/bitmap utilities, intrusive list container APIs, overflow-safe arithmetic helpers, RAID56 parity/recovery logic, rbtree core + augmentation support, plus simple compatibility shims (`sizes.h`, `trace.h`).

## Cross-file integration notes
- `bitops.h` underpins `bitmap.h` and general bit scanning operations.
- `rbtree_types.h` + `rbtree.h` + `rbtree.c` form the ordered-tree core.
- `rbtree_augmented.h` enables metadata-carrying trees, consumed by `interval_tree_generic.h`.
- `list.h` and `list_sort.c/.h` provide intrusive list data structures and sorting.
- `mktables.c` generates GF tables declared in `raid56.h` and used by `raid56.c`.
- `overflow.h` provides shared arithmetic safety primitives likely consumed across subsystems.
- `trace.h` is a userspace compatibility no-op tracing layer.

## Per-file research docs written
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/bitmap.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/bitops.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/interval_tree_generic.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/list.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/list_sort.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/list_sort.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/mktables.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/overflow.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/raid56.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/raid56.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/rbtree.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/rbtree.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/rbtree_augmented.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/rbtree_types.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/sizes.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-lib/trace.h_research.md`
