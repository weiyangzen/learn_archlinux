# Research: sources/base-system/systemd/src/libsystemd/sd-future/test-fiber-ops.c

Source group: `group-008703-a525c821f3d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd/sd-future/fiber-io.c`

- **Purpose**
  - Implements fiber-aware wrappers for blocking-style I/O (`read/write/readv/writev/recv/send/connect/recvmsg/sendmsg/recvfrom/sendto/accept/ppoll`) that suspend/resume the current fiber instead of blocking the thread.
- **Important symbols/config**
  - `fiber_io_operation()` is the core adapter: set fd nonblocking, do syscall once, if transient failure then arm I/O future and `sd_fiber_suspend()`, then retry.
  - Uses `ERRNO_IS_NEG_TRANSIENT`, `future_new_io`, `future_new_time_relative`, `EPOLL_POLL_COMMON_MASK`, `timespec_load`.
  - `sd_fiber_ppoll()` has explicit semantic guards: rejects impossible-wakeup cases (`n_fds==0 && !timeout`, or no effective wait sources).
- **Dependencies**
  - `sd-event`/`sd-future` runtime, `event-future.h` helpers, fd mode utilities (`fd_nonblock`/`nonblock_resetp`), time conversion utilities.
- **Integration role**
  - Bridge layer between libsystemd sync-style I/O helpers and cooperative fiber scheduler; enables existing code paths to run in either plain-thread or fiber context.
- **Risks**
  - Subtle ppoll compatibility edges (timeout vs readiness precedence, external `-ETIME` vs timer timeout disambiguation).
  - Correctness relies on retry-after-wakeup behavior and transient errno classification.
  - Temporary nonblocking toggles must always restore original fd mode.
- **Study notes**
  - Pay attention to comments around `sd_fiber_connect()` and `sd_fiber_ppoll()`; they document non-obvious API-compatibility decisions and races handled intentionally.

---

## `sources/base-system/systemd/src/libsystemd/sd-future/fiber.c`

- **Purpose**
  - Core fiber runtime: stack allocation/guarding, context switching, scheduler entry points, cancellation, sleep/await/timeouts, lifecycle/ref management.
- **Important symbols/config**
  - `Fiber` struct stores stack, jump contexts (`context`/`resume_context`), event sources, state machine, logging context swap storage, floating self-ref.
  - State model: `INITIAL/READY/SUSPENDED/CANCELLED/COMPLETED`.
  - Switching path: `fiber_init()` bootstrap via `ucontext`, runtime swaps via `sigsetjmp/siglongjmp_unchecked`.
  - ASan/Valgrind hooks (`__sanitizer_*_switch_fiber`, `VALGRIND_STACK_REGISTER`) and guard-page logic (`MADV_GUARD_INSTALL` fallback to `mprotect`).
- **Dependencies**
  - `sd-event` dispatch (`defer` + `exit` sources), `sd-future` ops integration, logging context subsystem, platform/arch abstractions (`STACK_GROWS_UP`).
- **Integration role**
  - Provides `sd_fiber_*` public API and future-ops backend for fibers, tying cooperative execution into event loop lifecycle and cancellation semantics.
- **Risks**
  - Context-switch correctness is architecture/toolchain sensitive (FORTIFY `siglongjmp` workaround, stack direction assumptions, atfork behavior).
  - Cleanup invariants are strict: freeing requires fiber not mid-stack-unwind.
  - Nested fiber/event-loop reentry complexity (tracked via per-fiber `resume_context` and current-fiber restoration).
- **Study notes**
  - Read `fiber_run()`, `fiber_swap()`, and `fiber_cancel()` together; they define the operational contract.
  - Logging context swap and atfork reset are easy to miss but critical for correctness outside happy path.

---

## `sources/base-system/systemd/src/libsystemd/sd-future/sd-future.c`

- **Purpose**
  - Generic future primitive: state/result, callbacks, waiter fanout, cancellation hooks, and typed backend via `sd_future_ops`.
- **Important symbols/config**
  - `struct sd_future` fields: refcount, pending/resolved state, result, waiter set, callback/userdata, ops, backend-private pointer.
  - `sd_future_resolve()` self-ref guards against callback-induced final unref during waiter dispatch.
  - Auto fiber integration: `sd_future_new()` defaults callback to `fiber_resume_trampoline` when created inside a fiber.
  - `sd_future_new_wait()` creates dependent wait futures linked through `target->waiters`.
- **Dependencies**
  - Set container (`set.h`), logging for best-effort cancellation wait failures, fiber API for suspend/await fast path.
- **Integration role**
  - Shared async substrate used by fiber scheduler, I/O/time futures, and wait combinators.
- **Risks**
  - Re-entrant resolve/callback behavior can be tricky; ownership transfer of waiter set avoids iterator invalidation.
  - `sd_future_cancel_wait_unref()` behavior differs by context (fiber vs non-fiber), affecting shutdown semantics.
- **Study notes**
  - Understand distinction between backend `ops->cancel` and final `sd_future_resolve`; fibers intentionally resolve themselves on completion path.

---

## `sources/base-system/systemd/src/libsystemd/sd-future/test-fiber-io.c`

- **Purpose**
  - Extensive behavioral tests for fiber-aware I/O wrappers and fiber-side `ppoll` semantics.
- **Important symbols/config**
  - Covers fast-path fallback (outside fiber), suspend/resume ordering via shared `order` fields, cancellation while blocked, concurrent waiters, blocking-fd mode restoration.
  - Exercises APIs: `sd_fiber_read/write/readv/writev/recv/send/connect/recvmsg/sendmsg/recvfrom/sendto/accept/ppoll`.
  - Uses `sd_event_set_exit_on_idle(true)` and priority controls to force deterministic scheduling.
- **Dependencies**
  - UNIX pipes/socketpairs/AF_UNIX listeners, ancillary fd passing (`SCM_RIGHTS`), nonblocking and pipe size controls.
- **Integration role**
  - Regression safety net for subtle semantics in `fiber-io.c`, especially compatibility with traditional syscall expectations.
- **Risks**
  - Timing/scheduling assumptions can be brittle if event-loop behavior changes.
  - Some tests depend on kernel/socket behavior details (abstract sockets, readiness timing).
- **Study notes**
  - Good map of expected API contracts; the cancellation and blocking-preservation tests are especially high-value for refactors.

---

## `sources/base-system/systemd/src/libsystemd/sd-future/test-fiber-ops.c`

- **Purpose**
  - Tests dispatch of generic loop/process helpers through fiber operations hooks (`FiberOps`) and mixed blocking/nonblocking semantics.
- **Important symbols/config**
  - Validates `pidref_wait_for_terminate` in fibers (single/multiple/concurrent).
  - Validates `loop_read/loop_write/loop_read_exact/loop_write_full/ppoll_usec` under fiber suspension, timeout, and `timeout==0`/`do_poll==false` branches.
  - Uses controlled pipe buffer sizing (`F_SETPIPE_SZ`) to force blocking/timeouts portably.
- **Dependencies**
  - `io-util` loop helpers, `pidref` process helpers, event loop + fiber scheduler.
- **Integration role**
  - Ensures non-fiber-oriented utility APIs transparently cooperate with fibers through hook indirection, without semantic regressions.
- **Risks**
  - Cross-architecture variability (page size/pipe buffering) is mitigated but still a maintenance hotspot.
  - Incorrect dispatch could deadlock whole-thread instead of yielding cooperatively.
- **Study notes**
  - These tests clarify policy differences for nonblocking vs blocking fds when caller asks for “no wait” options.

---

## `sources/base-system/systemd/src/libsystemd/sd-future/test-fiber.c`

- **Purpose**
  - Core fiber runtime tests: scheduling, yielding, priorities, cancellation propagation, nested fibers, await chains, floating refs, timeout scopes, per-thread/per-fiber state behavior, stack guard.
- **Important symbols/config**
  - Exercises `sd_fiber_new/yield/suspend/sleep/await/get_current/get_priority/set_floating`.
  - Verifies nested `fiber_run()` safety and restoration (`current_fiber`, resume context integrity).
  - Validates timeout macros (`SD_FIBER_TIMEOUT`, `SD_FIBER_WITH_TIMEOUT`) and nested timeout behavior.
  - Tests signal-mask behavior (per-thread) and log-context behavior (per-fiber swap).
- **Dependencies**
  - `sd-event`, `sd-future`, process helpers for crash/guard-page test, log-context utilities.
- **Integration role**
  - Primary correctness suite for fiber engine invariants and lifecycle guarantees relied on by I/O and future layers.
- **Risks**
  - Many tests encode nuanced invariants; runtime refactors can break semantics without obvious compile failures.
  - Stack-overflow guard test is intentionally fatal-path and environment-sensitive (ASan/Valgrind guarded).
- **Study notes**
  - Prioritize understanding nested-run, cancellation, floating-ref, and timeout tests; they represent the most failure-prone real-world edges.

