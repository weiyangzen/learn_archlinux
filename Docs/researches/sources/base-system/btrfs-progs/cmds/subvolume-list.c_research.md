# Research: `sources/base-system/btrfs-progs/cmds/subvolume-list.c`

## Purpose
Implements `btrfs subvolume list`, including subvolume discovery via tree-search ioctls, filtering, sorting, path resolution, and output rendering in default/table/json styles.

## Important symbols and control surface
- Command entry: `cmd_subvolume_list(...)` (`DEFINE_SIMPLE_COMMAND` or JSON-capable variant under `EXPERIMENTAL`).
- Core data model: `struct root_info` stored in RB trees:
  - Lookup tree (`rb_node`) by `root_id`.
  - Sorted view tree (`sort_node`) by configured comparers.
- Discovery pipeline:
  - `list_subvol_search` scans root tree for `BTRFS_ROOT_ITEM_KEY` and `BTRFS_ROOT_BACKREF_KEY`.
  - `lookup_ino_path` populates per-root relative names via `BTRFS_IOC_INO_LOOKUP`.
  - `resolve_root` walks backrefs to build `full_path` and mark deleted roots.
- Filtering/sorting framework:
  - Filter set and comparer set with dynamic growth (`btrfs_list_setup_filter`, `btrfs_list_setup_comparer`).
  - Filter funcs for snapshot/readonly/deleted/gen/cgen/top-level/parent-uuid/path modes.
  - Sort funcs for rootid/ogen/gen/path plus order prefix parsing in `--sort`.
- Output:
  - Column toggles via `btrfs_list_setup_print_column`.
  - Renderers: default, table, raw, and JSON (`format-output` integration).

## Dependencies
- Tree-search ioctl helpers (`common/tree-search.h`) and Btrfs root/backref structures.
- RB-tree utilities for in-memory index/sort organization.
- UUID utilities and output formatter abstraction.
- Shared subvolume rowspec (from `subvolume.c`) when JSON output is enabled.

## Integration role
This file is the read/report layer for subvolume topology and metadata. Other subvolume commands mutate state; this one reconstructs graph/path relationships from root-tree primitives and presents operator-friendly filtered views.

## Risks and edge cases
- Deleted or partially-resolved backref chains are handled by synthetic states (`DELETED`, `<FS_TREE>/...`), which may affect script assumptions.
- Memory ownership is nontrivial (`name`, `path`, `full_path`) across updates and tree lifetimes; future edits must preserve free paths.
- Sorting parser mutates tokens with `strtok`; option parsing behavior depends on mutable buffer semantics.
- Large filesystems can produce many roots; in-memory RB tree growth and repeated resolution work may become expensive.

## Study notes
- Start with `cmd_subvolume_list` options to map user flags to filter/comparer setup.
- Then read `list_subvol_search` + `resolve_root` together; they define correctness of displayed hierarchy.
- Finally review layout-specific printers to understand default vs table vs JSON output contracts.
