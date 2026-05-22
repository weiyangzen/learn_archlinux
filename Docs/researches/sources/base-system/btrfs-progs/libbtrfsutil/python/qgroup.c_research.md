# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/qgroup.c

## Purpose
Implements Python `QgroupInherit` type used to pass qgroup inheritance rules to subvolume create/snapshot operations.

## Important Symbols / Config
- Lifecycle:
  - `QgroupInherit_init` -> `btrfs_util_qgroup_inherit_create`.
  - `QgroupInherit_dealloc` -> `btrfs_util_qgroup_inherit_destroy`.
- Dynamic attribute handling:
  - `groups` attribute is synthesized from `btrfs_util_qgroup_inherit_get_groups` and returned as Python list.
- Method:
  - `add_group(qgroupid)` -> `btrfs_util_qgroup_inherit_add_group`.
- Type object exported as `btrfsutil.QgroupInherit`.

## Dependencies
- Uses shared helper `list_from_uint64_array` from `module.c` and error mapping from `error.c`.
- Consumed by `create_subvolume` and `create_snapshot` in `subvolume.c`.

## Integration Role
Provides a typed bridge for quota-group inheritance configuration from Python into libbtrfsutil’s C structures.

## Risks
- `groups` is recomputed each access; large lists may incur repeated conversion overhead.
- Type checking is strict in callers (`O!` parsing), so alternative duck-typed objects are not accepted.

## Study Notes
- Interface intentionally minimal: construct, add IDs, inspect `groups`.
