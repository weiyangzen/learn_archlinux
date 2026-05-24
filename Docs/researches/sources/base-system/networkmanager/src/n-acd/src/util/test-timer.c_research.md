# Research: sources/base-system/networkmanager/src/n-acd/src/util/test-timer.c

Source group: `group-004081-8123cec24afa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/n-acd/src/util/test-timer.c`
- **Purpose**
  - Unit/integration-style tests for the timer utility: API behavior, ordering/pop behavior under load, and Linux `timerfd` arming semantics.
- **Important symbols/config**
  - `N_TIMEOUTS` (`10000`): stress count for random timeout scheduling.
  - `test_api()`: basic schedule/pop/unschedule contract.
  - `test_pop()`: validates ordered popping and rearming behavior across many entries.
  - `test_arm()`: validates independent timerfd arming/disarming behavior.
- **Dependencies**
  - Internal: `timer.h` API (`timer_init`, `timer_pop_timeout`, `timer_rearm`, `timeout_schedule`, `timeout_unschedule`).
  - External: `poll(2)`, `read(2)`, `timerfd_*`, `c_assert`, libc randomness.
- **Integration role**
  - Verifies how callers are expected to drive the timer from an event loop: wait on `timer.fd`, consume fd event, repeatedly pop due timeouts, then `timer_rearm()`.
- **Risks / observations**
  - In `test_arm()`, second fd creation checks `c_assert(fd1 >= 0)` instead of `fd2`; this can hide `fd2` creation failure.
  - `test_pop()` uses random times without seeding; deterministic enough for ordering checks, but distribution varies run-to-run.
- **Study notes**
  - Test data treats timeout values as absolute comparable integers; real usage should use consistent clock-domain timestamps (see `timer_now()`).

## FILE: `sources/base-system/networkmanager/src/n-acd/src/util/timer.c`
- **Purpose**
  - Core timeout scheduler built on Linux `timerfd` + in-memory RB-tree of `Timeout` entries.
- **Important symbols/config**
  - `timer_init()`: prefers `CLOCK_BOOTTIME`, falls back to `CLOCK_MONOTONIC` on `EINVAL`.
  - `timer_rearm()`: arms timerfd to earliest timeout (`TFD_TIMER_ABSTIME`) and caches `scheduled_timeout` to avoid redundant syscalls.
  - `timer_read()`: reads timerfd and returns `TIMER_E_TRIGGERED`, `0` (`EAGAIN`), or negative errno.
  - `timer_pop_timeout(timer, until, &t)`: pops earliest timeout if `<= until`.
  - `timeout_schedule()/timeout_unschedule()`: maintain RB-tree membership and rearm affected timer.
- **Dependencies**
  - `c-rbtree` for ordered timeout storage.
  - `c-stdaux` for assertions/helpers.
  - Linux `timerfd` + `clock_gettime`.
- **Integration role**
  - Acts as the timing backbone for higher-level event-driven logic: schedule absolute deadlines, poll fd, drain due tasks, and rearm.
- **Risks / observations**
  - `timer_pop_timeout()` clears `timeout->timeout` but does **not** clear `timeout->timer`; this leaves ambiguous post-pop object state and could cause incorrect `timeout_unschedule()`/reschedule behavior if caller assumes fully detached state.
  - Heavy reliance on `c_assert` means many invariants are debug-enforced; behavior under assertion-disabled builds depends on those assumptions remaining true.
  - API assumes absolute timestamps in nanoseconds on `timer->clock`; mixing clock domains would break ordering/firing correctness.
- **Study notes**
  - Duplicate timeout values are intentionally allowed (equal keys inserted to right branch).
  - `scheduled_timeout == 0` is the “disarmed/no-timeout” sentinel.

## FILE: `sources/base-system/networkmanager/src/n-acd/src/util/timer.h`
- **Purpose**
  - Public interface and data structure definitions for timer/timeout management.
- **Important symbols/config**
  - `struct Timer`: `fd`, selected `clockid_t`, RB-tree, and `scheduled_timeout` cache.
  - `struct Timeout`: back-pointer to owning `Timer`, RB-node, absolute timeout value.
  - `TIMER_NULL` / `TIMEOUT_INIT`: required initializers for safe zero/empty state.
  - Event enum includes `TIMER_E_TRIGGERED`.
- **Dependencies**
  - `c-rbtree`, `c-stdaux`, POSIX time/unistd headers.
- **Integration role**
  - Defines contracts consumers must follow: initialize objects with macros, schedule/unschedule through helpers, pop due timeouts by deadline.
- **Risks / observations**
  - API signature names (`now`, `timerp`) are terse and can obscure that `timer_pop_timeout()` uses an arbitrary cutoff, not necessarily current time.
  - Exposed structs imply callers can mutate internals; misuse could violate RB-tree/timer invariants.
- **Study notes**
  - All timeout values are `uint64_t` nanoseconds; caller must provide consistent absolute timeline values and lifecycle discipline for `Timeout` objects.

