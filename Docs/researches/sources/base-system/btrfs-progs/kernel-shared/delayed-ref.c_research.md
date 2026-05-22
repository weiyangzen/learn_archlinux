# Research: sources/base-system/btrfs-progs/kernel-shared/delayed-ref.c

## Purpose
Implements delayed reference infrastructure for extent backref updates, batching and merging ref operations in RB trees before commit-time processing.

## Important Symbols / Config
- Cache objects:
  - `btrfs_delayed_ref_head_cachep`, `btrfs_delayed_tree_ref_cachep`, `btrfs_delayed_data_ref_cachep`, `btrfs_delayed_extent_op_cachep`.
- Comparison/indexing:
  - `comp_tree_refs`, `comp_data_refs`, `comp_refs`.
  - RB insertion helpers: `htree_insert` (heads), `tree_insert` (ref nodes).
- Head/ref lifecycle:
  - `find_ref_head`, `btrfs_select_ref_head`, `btrfs_delete_ref_head`.
  - `drop_delayed_ref`, `insert_delayed_ref`, `merge_ref`, `btrfs_merge_delayed_refs`.
- Initialization/update:
  - `init_delayed_ref_head`, `init_delayed_ref_common`, `update_existing_head_ref`, `add_delayed_ref_head`.
- Public entrypoints:
  - `btrfs_add_delayed_tree_ref`
  - `btrfs_destroy_delayed_refs`
  - subsystem init/exit (`btrfs_delayed_ref_init`, `btrfs_delayed_ref_exit`).

## Dependencies
- Includes `rbtree.h`, `ctree.h`, `delayed-ref.h`, `transaction.h`, `messages.h`.
- Tied to transaction-scoped `btrfs_delayed_ref_root` bookkeeping.

## Integration Role
Provides the aggregation layer that reduces immediate extent-tree churn during metadata operations; transaction commit logic relies on these queued refs for final consistency.

## Risks
- Ref merge/action inversion logic is subtle; mistakes can invert net refcount effects.
- In-tree/list bookkeeping (`ref_node`, `add_list`, counters) must remain coherent to avoid leaks or stale refs.
- Contains several assertions; state corruption can escalate quickly.

## Study Notes
- Follow two trees: head tree by `bytenr`, per-head ref tree by typed comparator.
- Distinguish `ref_mod` vs `total_ref_mod` semantics when auditing accounting changes.
