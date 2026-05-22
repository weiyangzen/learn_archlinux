# Group Research Trace: group-000868-15fed52bacfa

## Scope Summary
- Group focuses on `btrfs-progs/common` foundational utilities: device discovery/prep, cache/tree repair, parsing, output/help frameworks, send-stream decode, and generic data structures.
- Source mix is entirely text C/C headers in this manifest; no binary/unreadable files encountered.
- Integration pattern: these files form shared infrastructure consumed by command implementations and check/repair workflows rather than standalone end-user commands.

## Cross-Cutting Observations
- High-impact mutation paths (device prep, cache repair, root-tree updates) use transaction/error-abort patterns, but caller-side policy flags strongly influence behavior.
- Common utility layers (`messages`, `parse-utils`, `path-utils`, `format-output`) centralize behavior consistency but can terminate process on some invalid states by design.
- Several modules are build-conditional (`ENABLE_BOX`, `INJECT`, `__ANDROID__`, `BTRFS_ZONED`, `HAVE_LIBUDEV`, `EXPERIMENTAL`), so effective runtime surface depends heavily on build configuration.

## Per-file Docs Produced
- `Docs/researches/sources/base-system/btrfs-progs/common/array.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/array.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/box.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/clear-cache.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/clear-cache.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/compat.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/compat.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/cpu-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/cpu-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/defs.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/device-scan.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/device-scan.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/device-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/device-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/extent-cache.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/extent-cache.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/extent-tree-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/extent-tree-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/filesystem-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/filesystem-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/format-output.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/format-output.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/fsfeatures.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/fsfeatures.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/help.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/help.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/inject-error.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/inject-error.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/internal.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/messages.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/messages.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/open-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/open-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/parse-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/parse-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/path-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/path-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/rbtree-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/rbtree-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/root-tree-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/root-tree-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/send-stream.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/send-stream.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/send-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/send-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/sort-utils.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/sort-utils.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/string-table.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/common/string-table.h_research.md`
