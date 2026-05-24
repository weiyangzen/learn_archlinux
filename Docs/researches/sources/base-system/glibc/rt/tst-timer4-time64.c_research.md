# Research: sources/base-system/glibc/rt/tst-timer4-time64.c

Source group: `group-002572-e25db6476b90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/rt/tst-timer-sigmask.c`
- **Purpose**: Verifies signal-mask behavior of POSIX timer callbacks created with `SIGEV_THREAD`.
- **Important symbols/configuration**:
  - `thread_handler(union sigval)`: reads current mask via `sigprocmask(SIG_BLOCK, NULL, &ss)`.
  - Validates blocked signals are not `SIGKILL`, `SIGSTOP`, and not glibc internal signals (`is_internal_signal`).
  - `pthread_barrier_t barrier`: synchronizes main test thread and timer callback thread.
  - Uses glibc test macros: `TEST_COMPARE`, `TEST_VERIFY`, `xpthread_barrier_*`.
- **Dependencies**: POSIX timers (`timer_create`, `timer_settime`), pthread barrier APIs, glibc support test framework, `<internal-signals.h>`.
- **Integration role**: Conformance/regression test for glibc’s internal `SIGEV_THREAD` implementation details around blocked signal sets.
- **Risks/edge cases**:
  - Assumes callback runs exactly once after short timer arm (`1ms`).
  - Time-sensitive behavior can be scheduler-dependent, but barrier reduces flakiness.
- **Study notes**: Good reference for expected glibc policy: timer helper threads should block almost all signals except unmaskable and internal-reserved ones.

---

### `sources/base-system/glibc/rt/tst-timer.c`
- **Purpose**: Dummy fallback test used when no real POSIX timer test implementation is present.
- **Important symbols/configuration**:
  - `do_test()` returns `1` if `_POSIX_TIMERS` is defined (indicating a missing proper test), else `0`.
  - Wired via `TEST_FUNCTION do_test ()` and `../test-skeleton.c`.
- **Dependencies**: Minimal (`<unistd.h>`, feature macro `_POSIX_TIMERS`, old glibc test skeleton).
- **Integration role**: Sentinel file to catch configuration/build situations where timer support exists but no specific test was selected.
- **Risks/edge cases**:
  - Not a behavioral test; only indicates test coverage wiring status.
- **Study notes**: Treat as harness plumbing, not functional timer validation.

---

### `sources/base-system/glibc/rt/tst-timer2.c`
- **Purpose**: Regression-style stress test for crashes when creating/deleting many timers (`SIGEV_THREAD` path).
- **Important symbols/configuration**:
  - Loop of 100 iterations calling `timer_create`, `timer_settime`, `timer_delete`.
  - Callback `thread(union sigval)` prints `"Timeout"`.
  - Uses 2-second initial and interval values.
  - Compiles active body only under `_POSIX_THREADS`.
- **Dependencies**: POSIX timers, pthread-enabled environment, legacy `test-skeleton.c`.
- **Integration role**: Exercises resource lifecycle and repeated create/delete patterns to catch robustness bugs.
- **Risks/edge cases**:
  - Logs errors but does not fail test on individual API failures; can mask regressions.
  - Callback side effects are minimal and race timing is not strictly verified.
- **Study notes**: Historically useful for crash detection, weak for strict correctness assertions.

---

### `sources/base-system/glibc/rt/tst-timer3.c`
- **Purpose**: Tests timer creation in a different thread and deletion/use in main thread (cross-thread ownership behavior).
- **Important symbols/configuration**:
  - `do_timer_create` runs `timer_create` in worker thread, returns timer ID via shared `sigev_value.sival_ptr`.
  - Main thread `pthread_create`/`pthread_join`, then `timer_settime` and `timer_delete`.
  - Uses `SIGEV_SIGNAL` + `SIGALRM`.
  - Iterates 100 times under `_POSIX_THREADS`.
- **Dependencies**: pthreads, POSIX timers, signal/event structures, legacy test skeleton.
- **Integration role**: Guards against incorrect per-thread timer ownership assumptions in implementation.
- **Risks/edge cases**:
  - Similar to `tst-timer2.c`, mostly logs failures rather than hard-asserting.
  - No explicit signal handler installed for `SIGALRM`; focus is lifecycle calls, not delivery semantics.
- **Study notes**: Key regression axis is “create in thread A, control/delete in thread B”.

---

### `sources/base-system/glibc/rt/tst-timer4-time64.c`
- **Purpose**: Builds/runs `tst-timer4.c` in a time64 test variant by inclusion.
- **Important symbols/configuration**:
  - Single line `#include "tst-timer4.c"`.
- **Dependencies**: Whatever build-system flags/ABI setup are applied for `-time64` variant; logic comes entirely from `tst-timer4.c`.
- **Integration role**: Reuses comprehensive timer test logic for 64-bit time ABI validation.
- **Risks/edge cases**:
  - Any hidden differences come from compile-time environment, not source logic here.
- **Study notes**: This file is a variant hook, not independent behavior.

---

### `sources/base-system/glibc/rt/tst-timer4.c`
- **Purpose**: Comprehensive functional test for POSIX timers across `SIGEV_NONE`, `SIGEV_SIGNAL`, and `SIGEV_THREAD`, including timing, payload, overrun, invalid-argument checks, periodic timers, and deletion.
- **Important symbols/configuration**:
  - Timer globals: `timer_none`, `timer_sig1`, `timer_sig2`, `timer_thr1`, `timer_thr2`.
  - Handlers/callbacks:
    - `sig1_handler`, `sig2_handler` validate `sig`, `si_signo`, `si_code == SI_TIMER`, timestamps, and stop timer after enough firings.
    - `thr1`, `thr2` validate callback execution, timestamps, payload values; `thr2` also checks `pthread_attr` guard size (`0` expected).
  - `check_ts(...)`: validates callback time is not earlier than expected offset.
  - Compile-time knobs:
    - `TEST_CLOCK` default `CLOCK_REALTIME`.
    - Optional `TEST_CLOCK_MISSING(TEST_CLOCK)` skip mechanism.
  - Error-path checks:
    - `timer_settime` with negative `tv_nsec` and `tv_nsec == 1000000000` must fail `EINVAL`.
    - `timer_getoverrun(timer_thr1)` expected `0`.
- **Dependencies**: pthread mutex/cond synchronization, signal `SA_SIGINFO`, POSIX timers/time APIs, `TEMP_FAILURE_RETRY`, glibc test skeleton.
- **Integration role**: Core RT timer correctness test reused by clock-specific wrappers (e.g., monotonic, time64 variants).
- **Risks/edge cases**:
  - Timing assertions are relative lower-bound checks; still susceptible to slow/loaded systems for long waits.
  - Uses polling (`nanosleep`) for signal counters; can increase runtime variance.
  - Contains disabled `#if 0` checks and one `FIXME`-guarded non-failing warning, so some semantics remain intentionally unresolved.
- **Study notes**:
  - Strong example of mixed signal-thread timer validation in one scenario.
  - Good map of expected `sigev_value` propagation (`sival_ptr` vs `sival_int`) and callback attribute handling.

---

### `sources/base-system/glibc/rt/tst-timer5.c`
- **Purpose**: Runs `tst-timer4` logic against `CLOCK_MONOTONIC` when available/supported.
- **Important symbols/configuration**:
  - Defines `TEST_CLOCK CLOCK_MONOTONIC`.
  - Defines `TEST_CLOCK_MISSING(clock)` via `setup_test()`.
  - `setup_test()` checks:
    - `sysconf(_SC_MONOTONIC_CLOCK) > 0`.
    - practical support by attempting `timer_create(CLOCK_MONOTONIC, ...)`.
  - Includes `tst-timer4.c` on success.
- **Dependencies**: Monotonic clock feature macros, `sysconf`, timer APIs, inherited dependencies from `tst-timer4.c`.
- **Integration role**: Feature-gated specialization ensuring the core timer suite is exercised on monotonic clock, not just realtime.
- **Risks/edge cases**:
  - Explicitly documents mismatch where `sysconf` may claim support but user-level timers reject it; test compensates with runtime probe.
- **Study notes**: Demonstrates robust “compile-time + runtime capability check” pattern before reusing shared test logic.

