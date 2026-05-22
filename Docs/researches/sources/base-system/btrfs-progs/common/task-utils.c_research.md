# Research: sources/base-system/btrfs-progs/common/task-utils.c

## Purpose
Implements a small task lifecycle abstraction around pthread worker threads plus periodic timerfd-based wakeups.

## Important Symbols/Config
- `task_init(...)`: allocates and initializes `task_info` with callbacks/private data.
- `task_start(...)`: optionally records `start_time`, resets item counter, starts thread via `pthread_create`.
- `task_stop(...)`: `pthread_cancel` + `pthread_join`, closes periodic timer fd, runs optional `postfn` callback.
- `task_deinit(...)`: frees task container.
- `task_period_start(...)`: creates `CLOCK_MONOTONIC` timerfd and arms periodic interval from `period_ms`.
- `task_period_wait(...)`: blocking read for expirations and accumulates missed wakeups.
- `task_period_stop(...)`: disarms timer, closes fd, marks fd as `-1`.

## Dependencies
- POSIX threads (`pthread_*`).
- Linux timerfd (`sys/timerfd.h`).
- `common/compat.h` for `fallthrough`/compat macros used elsewhere.

## Integration Role
Used by long-running operations that need cancellable background work and optional periodic progress cadence.

## Risks
- `timer_fd` sentinel values are inconsistent (`0` used as invalid in some paths, `-1` in stop path).
- `task_stop` uses cancellation; worker code must be cancellation-safe to avoid resource leaks.
- `task_period_start` returns `0` on timerfd creation failure path if fd equals 0 edge-case is mishandled.

## Study Notes
Before reuse in new modules, normalize timer fd invalid sentinel and audit thread cancellation points.
