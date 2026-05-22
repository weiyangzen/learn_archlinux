# Research: `sources/base-system/btrfs-progs/kernel-shared/delayed-ref.h`

## Purpose
Defines the delayed reference subsystem data model for Btrfs metadata/data ref accounting. This header is the contract for how delayed refs are represented, queued, merged, locked, and released during transaction processing.

## Important symbols and config
- `enum btrfs_delayed_ref_action`: operation type (`ADD/DROP ref`, `ADD extent`, `UPDATE head`).
- `struct btrfs_delayed_ref_node`: common queued-ref node (`bytenr`, `num_bytes`, `ref_mod`, `action`, `type`, refcount, tree linkage).
- `struct btrfs_delayed_ref_head`: per-extent coordination object, with `mutex`, `ref_tree`, `ref_add_list`, `total_ref_mod`, `ref_mod`, and reservation/space flags (`must_insert_reserved`, `is_data`, `is_system`).
- `struct btrfs_delayed_ref_root`: global delayed-ref root (`href_root`, `dirty_extent_root`, `num_entries`, `num_heads`, `pending_csums`, flags).
- Generic ref model: `enum btrfs_ref_type`, `struct btrfs_ref`, `struct btrfs_data_ref`, `struct btrfs_tree_ref`.
- Inline initializers: `btrfs_init_generic_ref`, `btrfs_init_tree_ref`, `btrfs_init_data_ref`.
- Memory/release helpers: `btrfs_alloc_delayed_extent_op`, `btrfs_free_delayed_extent_op`, `btrfs_put_delayed_ref`, `btrfs_put_delayed_ref_head`.
- Key APIs declared here: add/merge refs, head lookup/select/lock, delayed-ref reservation updates, cleanup/destruction.
- Conditional behavior: `CONFIG_BTRFS_FS_REF_VERIFY` adds `real_root` tracking for verification.

## Dependencies
- Core Btrfs types and constants: `ctree.h`, `uapi/btrfs_tree.h`.
- Kernel-style infra: `list.h`, `rbtree_types.h`, refcount, spinlock/mutex, kmem cache.
- External users are expected to provide implementations from delayed-ref and transaction modules.

## Integration role
- Central type layer used by delayed-ref producers (extent ops, tree/data ref updates) and delayed-ref runners.
- Bridges transaction-time ref mutation with space/accounting behavior (`btrfs_ref_head_to_space_flags`, reservation APIs).
- Supports qgroup-optimization semantics through `skip_qgroup` in `struct btrfs_ref` initialization helpers.

## Risks and caveats
- Refcount lifecycle is strict: `btrfs_put_delayed_ref()` assumes type correctness and will `BUG()` on invalid types.
- `ref_mod` semantics differ between head and child entries; misuse can cause refcount/accounting drift.
- Locking split (`head->mutex` plus `head->lock`) implies potential ordering bugs if callers mix responsibilities.
- `btrfs_alloc_delayed_extent_op()` uses `kmalloc` while free path uses kmem cache helper; relies on project-specific allocator compatibility.

## Study notes
- Read this together with delayed-ref implementation files to map how `ref_tree` ordering and `ref_add_list` fast-path are used.
- Track how `must_insert_reserved` and `total_ref_mod` influence delayed csum and space reservation behavior.
- Pay attention to how `skip_qgroup` is derived from `is_fstree()` checks in helper initializers.
