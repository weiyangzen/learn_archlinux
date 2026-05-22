# Research: sources/base-system/btrfs-progs/common/task-utils.h

## Purpose
Declares task and periodic timer abstractions for asynchronous operations in `btrfs-progs`.

## Important Symbols/Config
- `struct periodic_info`: `timer_fd`, `wakeups_missed` accounting.
- `struct task_info`: embeds periodic info, `pthread_t`, opaque private data, worker callback, post callback.
- Lifecycle API: `task_init`, `task_start`, `task_stop`, `task_deinit`.
- Periodic API: `task_period_start`, `task_period_wait`, `task_period_stop`.

## Dependencies
- `kerncompat.h` for fixed-width integer types.
- `<time.h>` and `<pthread.h>` for timing/thread primitives.

## Integration Role
Header-level contract used by worker-style command implementations that need common task controls without repeating pthread/timerfd glue.

## Risks
- Callback signatures are generic `void *`/`int` and rely on caller discipline for type safety.
- No ownership annotations for `private_data`; lifecycle conventions are implicit.

## Study Notes
Useful as a lightweight utility layer, but it is not a full job framework (no queueing, restart policy, or error propagation channel).
