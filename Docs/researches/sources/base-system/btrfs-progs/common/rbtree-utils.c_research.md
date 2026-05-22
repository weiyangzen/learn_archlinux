# Research: sources/base-system/btrfs-progs/common/rbtree-utils.c

- Purpose: Generic rb-tree insert/search/free wrappers with comparator callbacks.
- Important symbols/config: `rb_insert` (returns `-EEXIST` on compare-equal), `rb_search` (optional `next_ret` fallback), `rb_free_nodes`.
- Dependencies: kernel-style rb-tree implementation headers and callback types from `rbtree-utils.h`.
- Integration role: Core utility used by higher-level interval and cache structures (`extent-cache`, etc.).
- Risks: Comparator contract errors can corrupt tree ordering invariants or cause lookup anomalies.
- Study notes: `rb_search` supports “nearest-next” semantics, useful for interval scans.
