# Research: sources/base-system/btrfs-progs/kernel-shared/backref.h

## Purpose
Declares APIs and small helper structs for backreference, inode-reference, and path reconstruction operations.

## Important Symbols / Config
- `struct inode_fs_paths`: ties working `btrfs_path`, `fs_root`, and output `btrfs_data_container`.
- Callback type: `iterate_extent_inodes_t(inum, offset, root, ctx)`.
- Public API set includes:
  - Logical/extent lookup: `extent_from_logical`, `tree_backref_for_extent`.
  - Traversal: `iterate_extent_inodes`, `iterate_inodes_from_logical`.
  - Root and path helpers: `btrfs_find_all_roots`, `btrfs_ref_to_path`, `paths_from_inode`.
  - Allocation helpers: `init_data_container`, `init_ipath`, `free_ipath`.
  - Extref search: `btrfs_find_one_extref`.

## Dependencies
- `kerncompat.h` plus forward declarations for core Btrfs structs.

## Integration Role
Serves as the interface contract for backref consumers elsewhere in btrfs-progs; implementation details stay in `backref.c`.

## Risks
- API surface exposes raw pointers/offsets and callback-driven iteration; misuse can lead to incorrect path/inode attribution.

## Study Notes
- Read with `backref.c`; header gives signatures but not algorithmic assumptions.
