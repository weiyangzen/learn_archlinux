# Research: sources/base-system/btrfs-progs/kernel-shared/backref.c

## Purpose
Implements extent backreference resolution: mapping extents/logical addresses to referencing leaves, roots, inodes, and reconstructable filesystem paths.

## Important Symbols / Config
- Core structures:
  - `struct extent_inode_elem`: linked list of `(inum, offset)` pairs.
  - `struct __prelim_ref` + `struct pref_state`: staged backref resolution state.
- Extent/backref traversal pipeline:
  - `find_parent_nodes(...)` orchestrates inline refs, keyed refs, missing-key repair, indirect-ref resolution, and merge passes.
  - `__add_inline_refs`, `__add_keyed_refs`, `__add_missing_keys`, `__resolve_indirect_refs`, `__merge_refs`.
- Public APIs:
  - `btrfs_find_all_roots(...)`
  - `extent_from_logical(...)`
  - `iterate_extent_inodes(...)`
  - `iterate_inodes_from_logical(...)`
  - `paths_from_inode(...)`, `init_ipath(...)`, `free_ipath(...)`
  - `btrfs_ref_to_path(...)` path reconstruction utility.
  - `tree_backref_for_extent(...)` inline-tree-backref iterator wrapper.
- Important behavior:
  - Handles both direct and indirect refs.
  - Supports inode refs and extrefs traversal.
  - Uses `ulist` nodes with `aux` payload to carry inode lists.

## Dependencies
- Includes `accessors.h`, `ctree.h`, `disk-io.h`, `ulist.h`, `tree-checker.h`, `messages.h`, UAPI headers.
- Uses tree navigation/search APIs (`btrfs_search_slot`, `btrfs_next_leaf/item`, etc.).

## Integration Role
This is the key metadata reverse-mapping engine used by tooling that needs provenance of extents (which files/inodes/roots reference given storage regions).

## Risks
- Complex multi-phase logic with many temporary lists; high risk of subtle merge/count/path bugs.
- Extensive memory handling for linked inode lists and `ulist` aux pointers; leaks/UAF are possible if error paths regress.
- Some paths rely on `BUG_ON`/`WARN_ON`, so malformed metadata can escalate to hard failure.

## Study Notes
- Understand the staged model first: collect refs -> normalize/merge -> resolve parents -> project to roots/inodes/paths.
- `extent_item_pos` handling is critical for accurate file offset mapping within extents.
