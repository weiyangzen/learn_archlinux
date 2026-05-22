# Research: sources/base-system/btrfs-progs/kernel-shared/root-tree.c

## Purpose
Implements operations on root tree items/references: find latest root item, update/insert/delete root entries, and add root refs/backrefs.

## Important Symbols / Config
- Root item lifecycle:
  - `btrfs_find_last_root`
  - `btrfs_update_root`
  - `btrfs_insert_root`
  - `btrfs_del_root`
- Root reference insertion:
  - `btrfs_add_root_ref`
- Compatibility behavior:
  - auto-upgrade old root item size during update
  - sets `generation_v2` to match `generation` when writing

## Dependencies
- Tree/path APIs: `btrfs_search_slot`, `btrfs_insert_item`, `btrfs_del_item`, `btrfs_insert_empty_item`.
- Buffer IO helpers: read/write extent buffer, item/key accessors.
- Transaction APIs for abort and commit coordination.

## Integration Role
Core metadata mutator for subvolume/snapshot roots and root references; used by transaction commit flows and higher-level subvolume operations.

## Risks
- Uses `BUG_ON` on unexpected insert conflict in `btrfs_add_root_ref`, so bad assumptions escalate to hard failure.
- Root-item size migration path deletes/reinserts item; failure sequencing depends on robust transaction abort handling.

## Study Notes
- `btrfs_update_root` logs critical + aborts transaction on missing root key, treating it as corruption (`-EUCLEAN`).
- Clear distinction between root item key update and root ref key insertion semantics.
