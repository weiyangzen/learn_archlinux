# Research: sources/base-system/btrfs-progs/check/qgroup-verify.h

## Purpose
Public interface for qgroup verification/reporting/repair logic used by `btrfs check` and related tooling.

## Important symbols and configuration
- `int qgroup_verify_all(struct btrfs_fs_info *info)`: run full qgroup verification.
- `void report_qgroups(int all)`: print qgroup accounting differences.
- `int repair_qgroups(struct btrfs_fs_info *info, int *repaired, bool silent)`: repair bad qgroup info/status items.
- `int print_extent_state(struct btrfs_fs_info *info, u64 subvol)`: debug extent-to-root accounting view.
- `void free_qgroup_counts(void)`: release qgroup-count structures after reporting/repair.
- `void qgroup_set_item_count_ptr(u64 *item_count_ptr)`: wire external progress counter.

## Dependencies
- Includes `kerncompat.h` and `<stdbool.h>`.
- Forward declares `struct btrfs_fs_info`; keeps consumers decoupled from qgroup internals.

## Integration role
- Included by `check/main.c` and `mkfs/main.c` to orchestrate quota verification lifecycle.
- Defines the boundary between command workflow and qgroup implementation details in `qgroup-verify.c`.

## Risks and edge cases
- Lifecycle contract is implicit: callers must eventually invoke `free_qgroup_counts()` after verification/reporting/repair to avoid leaks.
- The API surface exposes global-state-driven behavior (not reentrant/thread-safe), though this is not obvious from prototypes alone.

## Study notes
- Header intentionally minimal: no data structures are exposed, only operational entry points.
- `repair_qgroups(..., bool silent)` supports both user-visible repair (check) and quiet repair (mkfs) paths.
