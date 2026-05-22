# Research: sources/base-system/btrfs-progs/kernel-shared/async-thread.h

## Purpose
Declares the public API and work item structure for Btrfs async/ordered workqueue subsystem.

## Important Symbols / Config
- `struct btrfs_work`: function pointers (`func`, `ordered_func`, `ordered_free`), `normal_work`, `ordered_list`, `flags`, owning `wq`.
- Function type: `typedef void (*btrfs_func_t)(struct btrfs_work *arg)`.
- Queue lifecycle APIs:
  - `btrfs_alloc_workqueue`, `btrfs_destroy_workqueue`, `btrfs_flush_workqueue`, `btrfs_workqueue_set_max`.
- Work lifecycle APIs:
  - `btrfs_init_work`, `btrfs_queue_work`.
- Introspection/congestion APIs:
  - `btrfs_work_owner`, `btrfs_workqueue_owner`, `btrfs_workqueue_normal_congested`.

## Dependencies
- Includes `kernel-lib/list.h` and `kerncompat.h`.
- Forward-declares `btrfs_fs_info`, `btrfs_workqueue`, and `btrfs_work`.

## Integration Role
Interface boundary used by other modules to submit asynchronous tasks without depending on internal queue implementation details.

## Risks
- API requires strict callback/lifetime discipline; incorrect `ordered_free` usage can leak or free early.
- Header alone does not encode threading guarantees; readers must pair with implementation.

## Study Notes
- Best read together with `async-thread.c` for ordering and memory-barrier semantics.
