# Research: sources/desktop/qtbase/tests/auto/corelib/thread/qlatch/CMakeLists.txt

Source group: `group-016012-c0b079b4af22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/auto/corelib/thread/qlatch/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/thread/qlatch/CMakeLists.txt)

- **Purpose**: Defines two auto-tests for `QLatch`: normal build (`tst_qlatch`) and fallback-path build (`tst_qlatch_fallback`).
- **Important symbols/config**:
  - `qt_internal_add_test(tst_qlatch ...)` builds from `tst_qlatch.cpp`.
  - `qt_internal_add_test(tst_qlatch_fallback ...)` additionally compiles internal sources `qatomicwait.cpp` and `qlatch.cpp`.
  - `DEFINES QATOMICWAIT_USE_FALLBACK` forces fallback atomic-wait behavior in the fallback test target.
  - `qt_internal_extend_target(... CONDITION WIN32 LIBRARIES synchronization)` adds Windows sync library only when needed.
- **Dependencies**:
  - `Qt::CorePrivate` (private internals under test).
  - `Qt::Test` (Qt test framework).
  - `synchronization` on Win32 for fallback variant.
- **Integration role**: Ensures CI/test matrix validates both default and forced-fallback synchronization implementations without duplicating test logic.
- **Risks**:
  - Relative source paths to corelib internals are brittle to tree refactors.
  - Fallback test may diverge from production linkage assumptions because it compiles implementation files directly.
- **Study notes**:
  - This file is a build-time switchboard for backend coverage, not functional test logic itself.
  - The fallback target is key to regression detection in non-primary wait primitives.

## [sources/desktop/qtbase/tests/auto/corelib/thread/qlatch/tst_qlatch.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/thread/qlatch/tst_qlatch.cpp)

- **Purpose**: Concurrency correctness test suite for `QLatch` across basic semantics and multi-thread interleavings.
- **Important symbols/config**:
  - `#ifdef QATOMICWAIT_USE_FALLBACK` renames test class to avoid symbol/main collisions between normal and fallback targets.
  - `Repeats = 16`, `MaxThreads = 4` control stress breadth.
  - `JThread` RAII wrapper guarantees `join()` in destructor, reducing leaked/joinable-thread failures.
  - Test slots:
    - `basics()` checks zero/one/multi countdown semantics and non-deadlocking `wait()`.
    - `simple()` validates one worker + one waiter ordering variants.
    - `multipleWorkersSingleWaiter*`, `singleWorkerMultipleWaiters*`, `multipleWorkersAndWaiters*` exercise high-count countdown, waiter fan-out, and start-order permutations.
- **Dependencies**:
  - `private/qlatch_p.h` (private API under test).
  - `<QtTest>` for test macros, `qSleep`, data-driven rows.
  - `<thread>`, `std::array`, `std::unique_ptr`, chrono literals.
- **Integration role**: Shared by both CMake targets, so identical behavioral assertions validate both default and fallback synchronization internals.
- **Risks**:
  - Timing/scheduling sensitivity: sleeps and interleavings can still leave rare flaky windows on heavily loaded CI.
  - Assertions focus on `pending()==0` post-wait; they do not deeply probe fairness/starvation behavior.
  - Large row (`count=32768`) increases stress but may hide platform-specific timeout/resource constraints if CI limits are tight.
- **Study notes**:
  - Core invariant repeatedly enforced: once `wait()` returns, `pending()` must be `0` for all waiters.
  - Test design intentionally varies launch order (`worker first`, `waiter first`, interleaved) to catch races rather than only steady-state correctness.
  - The sentinel-filled arrays (`0xcd...`, `0xfe...`) are useful patterns for detecting missed waiter writes in concurrent tests.

