# qgroup.c Research

## Purpose
Implements `btrfs qgroup` subcommands: listing (`show`), relation management (`assign`/`remove`), lifecycle (`create`/`destroy`), limits (`limit`), and stale cleanup (`clear-stale`). It is the main userspace qgroup model/formatting layer over quota-tree ioctls and sysfs status checks.

## Important Symbols / Config
- Core in-memory graph:
  - `struct btrfs_qgroup` (id, path, stale flag, info/limit payloads, parent/child lists)
  - `struct qgroup_lookup` (RB tree + quota status flags)
  - `struct btrfs_qgroup_list` (edge between parent/member qgroups)
- Query/build functions:
  - `__qgroups_search`, `qgroups_search_all`, `btrfs_qgroup_query`
  - `update_qgroup_info`, `update_qgroup_limit`, `update_qgroup_relation`
- Filtering/sorting:
  - filter funcs: `filter_by_parent`, `filter_by_all_parent`
  - comparers: qgroupid/path/rfer/excl/max_*
  - dynamic sets: `qgroup_alloc_filter_set`, `qgroup_alloc_comparer_set`
- Output:
  - table columns in `btrfs_qgroup_columns[]`
  - JSON formatter via `qgroup_show_rowspec` + `fmt_*`
- Status sanity:
  - `print_status_flag_warning`
  - `check_qgroup_sysfs_inconsistent`
- Subcommands registered in `qgroup_cmd_group`.

## Dependencies
- Kernel UAPI and tree-search ioctl wrappers: `kernel-shared/uapi/btrfs*.h`, `common/tree-search.h`
- Subvolume introspection via `libbtrfsutil`
- Formatting and unit helpers: `common/format-output.h`, `common/units.h`
- sysfs helpers for `qgroups/inconsistent`

## Integration Role
- Serves as authoritative userspace qgroup inventory and presentation layer.
- Used by direct CLI (`btrfs qgroup ...`) and helper API (`btrfs_qgroup_query`) consumed by other command modules.
- Bridges quota-tree records, sysfs consistency state, and subvolume path resolution into a coherent report.

## Risks
- Complexity is high: many mutable RB/list relations and dynamic filter/comparer allocations.
- `clear-stale` behavior depends on kernel semantics and inconsistent-mode/squota state; deletion may partially succeed.
- Path/stale inference can drift from user expectation during subvolume deletion windows.
- Some sysfs checks appear fd-mixup-prone (`check_qgroup_sysfs_inconsistent` opens one fd but reads with another fd variable).

## Study Notes
- Read this in three passes: (1) qgroup model/build, (2) filter/sort/print pipeline, (3) mutating commands.
- For troubleshooting output mismatches, inspect `qgroup_setup_print_column`, `update_columns_max_len`, and JSON rowspec.
- For correctness, compare stale detection path (`btrfs_util_subvolume_get_info_fd`) vs quota-tree contents.
