# Group Research: group-000876-4246f3e6b0e5

## Group Summary
This group covers Btrfs `kernel-shared` foundational metadata code and interfaces: accessor generation, async workqueue abstraction, backreference resolution, compression API contracts, core B-tree (`ctree`) operations, and delayed reference batching.

Key integration theme: these files collectively define how userspace btrfs-progs mirrors kernel tree/block semantics while preserving on-disk format correctness through common accessor and search/mutation primitives.

## Per-File Research Docs
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/README.md_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/accessors.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/accessors.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/async-thread.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/async-thread.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/backref.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/backref.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/compression.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/ctree.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/ctree.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/kernel-shared/delayed-ref.c_research.md`

## Notes
- All manifest files were text and readable; no binary-provenance fallback reports were needed.
- Output paths preserve source tree shape under `Docs/researches/sources/...`.
