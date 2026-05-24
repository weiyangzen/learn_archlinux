# Research: sources/base-system/systemd/src/libsystemd/sd-event/test-event-future.c

Source group: `group-008701-18022bf3b094`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd/sd-event/event-future.c`
- **Purpose:** Bridges `sd_event` sources into `sd_future` objects (I/O and timer futures) and provides `event_run_suspend()` for running an inner event loop while a fiber is scheduled by an outer loop.
- **Important symbols/config:**
  - `IoFuture`/`TimeFuture` private payloads.
  - `io_future_ops` and `time_future_ops` (`alloc/free/cancel/set_priority`).
  - `io_handler()` resolves future with `revents`, with special `EPOLLERR` handling via `SO_ERROR`.
  - `future_new_io()` duplicates fd (`F_DUPFD_CLOEXEC`) to avoid epoll duplicate-fd conflicts and sets source to `SD_EVENT_ONESHOT`.
  - `future_new_time[_relative]()` optionally resolves timer with custom `result` (e.g. `-ETIMEDOUT` style flow).
  - `event_run_suspend()` fast-paths prepare/wait/dispatch, otherwise waits via outer-loop futures and `sd_fiber_suspend()`.
- **Dependencies:** `sd-event`, `sd-future`, fiber APIs (`sd_fiber_is_running/get_priority/suspend/get_event`), fd/socket helpers, error helpers.
- **Integration role:** Core glue for cooperative nested event loops in fiber mode; used by `sd_event_run()` fiber path in `sd-event.c`.
- **Risks:** Subtle edge cases around `EPOLLERR` interpretation, cancellation ordering, and nested loop state transitions after wakeup.
- **Study notes:** Compare to `io_uring` poll result conventions; track lifecycle: create source -> one-shot trigger -> resolve future -> cleanup/cancel.

## `sources/base-system/systemd/src/libsystemd/sd-event/event-future.h`
- **Purpose:** Internal header exposing future helpers and fiber suspend runner.
- **Important symbols/config:** `future_new_io`, `future_new_time`, `future_new_time_relative`, `event_run_suspend`.
- **Dependencies:** `sd-forward.h` forward declarations.
- **Integration role:** API boundary between core loop (`sd-event.c`) and future/fiber bridging logic.
- **Risks:** Small surface, but correctness depends on `event-future.c` semantics.
- **Study notes:** Treat as private internal contract, not standalone behavior.

## `sources/base-system/systemd/src/libsystemd/sd-event/event-source.h`
- **Purpose:** Defines internal event-source model and wakeup payload structures used by `sd-event`.
- **Important symbols/config:**
  - `EventSourceType` and `WakeupType` enums.
  - `struct sd_event_source`: shared metadata (`enabled`, `pending`, `priority`, rate-limit fields) plus per-type union (`io/time/signal/child/defer/post/exit/inotify/pressure`).
  - `clock_data`, `signal_data`, `inode_data`, `inotify_data`.
- **Dependencies:** `sd-event.h`, `sd-forward.h`, list/hash/rate-limit/inotify helpers.
- **Integration role:** Memory layout and state bookkeeping backbone for all source creation/dispatch/GC logic in `sd-event.c`.
- **Risks:** High coupling and complex ownership flags (`owned`, `pidfd_owned`, `process_owned`, buffered/pending counters).
- **Study notes:** Understand bitfields and queue-index fields (`pending_index`, `earliest_index`, etc.) before tracing scheduler behavior.

## `sources/base-system/systemd/src/libsystemd/sd-event/event-util.c`
- **Purpose:** Utility layer for reusable event-source operations and wrappers.
- **Important symbols/config:**
  - `event_source_hash_ops` with value destructor `sd_event_source_disable_unref`.
  - `event_reset_time` / `event_reset_time_relative` for reuse-or-create timer logic.
  - `event_add_time_change` creates a clock-change-triggered IO source.
  - `event_add_child_pidref` / `event_source_get_child_pidref` bridge `PidRef` and child sources.
  - `event_forward_signals` forwards selected signals to a child source; uses encoded `si_code` flags (`SI_FLAG_FORWARD`, `SI_FLAG_POSITIVE`).
- **Dependencies:** logging/time/pidref/fd utilities and `sd-event` API.
- **Integration role:** Shared helpers used by higher-level components to avoid duplicating common event setup patterns.
- **Risks:** `event_reset_time` intentionally does not update callback (possible surprise); signal-code rewriting is subtle.
- **Study notes:** Good file to learn intended higher-level usage patterns of raw `sd_event_source_*` APIs.

## `sources/base-system/systemd/src/libsystemd/sd-event/event-util.h`
- **Purpose:** Declarations for `event-util.c` helpers and shared macro utilities.
- **Important symbols/config:**
  - `PROTECT_EVENT(e)` macro keeps an event object alive across callbacks.
  - Timer reset helpers, child/pidref helpers, signal forwarding APIs, batch unref helper.
  - `event_source_disable()` inline convenience wrapper.
- **Dependencies:** `sd-event.h`, `sd-forward.h`.
- **Integration role:** Common internal include for sd-event-adjacent modules.
- **Risks:** Macro lifetime semantics (`PROTECT_EVENT`) must be used carefully in callback-heavy paths.
- **Study notes:** Use this header as quick map of non-public helper surface.

## `sources/base-system/systemd/src/libsystemd/sd-event/sd-event.c`
- **Purpose:** Main implementation of `sd-event` loop: source registration, readiness collection, priority/rate-limit scheduling, dispatch, lifecycle/ownership, and public API surface.
- **Important symbols/config:**
  - Core structs and comparators for pending/prepare/time/exit priority queues.
  - Source management: `source_new`, `source_disconnect`, `source_free`, registration/unregistration for IO/child/pidfd/pressure.
  - Event kinds: IO, timers, signals, children, defer/post/exit, inotify, PSI pressure, watchdog.
  - Loop pipeline: `sd_event_prepare` -> `sd_event_wait` -> `sd_event_dispatch`; `sd_event_run` wraps this and now delegates to `event_run_suspend()` in fiber mode.
  - Timer behavior: `DEFAULT_ACCURACY_USEC`, `sleep_between()` perturbation/coalescing, timerfd rearming.
  - Runtime toggles: `SD_EVENT_PROFILE_DELAYS`, `exit_on_idle`, watchdog integration.
- **Dependencies:** Linux primitives (`epoll`, `timerfd`, `signalfd`, `inotify`, `pidfd`, PSI), plus many systemd utility libs (prioq/hashmap/list/log/time/signal/etc.).
- **Integration role:** Central scheduler/runtime for libsystemd async/event consumers; all helper files plug into this core.
- **Risks:**
  - High complexity and many state transitions (`INITIAL/ARMED/PENDING/RUNNING/EXITING/FINISHED`) make reentrancy and error-path handling delicate.
  - Priority/race handling between epoll and child events is subtle (explicit threshold loop workaround).
  - Inotify mask coalescing has kernel API limitations acknowledged in comments.
  - Ownership and deferred free (`dispatching` hack, floating refs, process-owned child cleanup) are easy regression points.
- **Study notes:** Best read path is: creation (`sd_event_new`) -> add source (`sd_event_add_*`) -> wait/process (`process_*`) -> dispatch (`source_dispatch`) -> teardown.

## `sources/base-system/systemd/src/libsystemd/sd-event/test-event-future.c`
- **Purpose:** Tests fiber-aware `sd_event_run`/`sd_event_loop` behavior and regressions around suspension/resume.
- **Important symbols/config:**
  - Tests cover: nested inner loop in fiber, timeout behavior, zero-timeout immediate return, immediate IO dispatch, IO wake during suspension, repeated run-loop consistency, timer wake during suspension.
  - Shared callbacks: `timer_callback`, `io_callback`, `inner_timer_handler`.
- **Dependencies:** `sd-event`, `sd-future`/fiber support, test harness macros, `pipe2`, monotonic timing constants.
- **Integration role:** Validates `event_run_suspend()` path and state cleanup in multi-iteration/error-prone scenarios.
- **Risks:** Time-based tests (5ms/10ms) can be sensitive under heavy load, but assertions mostly check semantic outcomes rather than strict timing.
- **Study notes:** Useful executable spec for expected `sd_event_run()` return semantics (`0` timeout, `>0` dispatched, `<0` error) in fiber contexts.

