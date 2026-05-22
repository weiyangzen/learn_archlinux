# Research: sources/base-system/btrfs-progs/common/extent-tree-utils.h

- Purpose: Declaration of extent-tree iteration helper.
- Important symbols/config: `btrfs_next_extent_item(struct btrfs_root*, struct btrfs_path*, u64 max_objectid)`.
- Dependencies: Forward declarations only, minimizing include fanout.
- Integration role: Lightweight API boundary for extent scan helper logic.
- Risks: None in header itself; semantic correctness depends on caller path state.
- Study notes: Keeps interface intentionally narrow and single-purpose.
