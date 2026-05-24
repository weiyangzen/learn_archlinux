# Research: sources/desktop/qtbase/tests/auto/corelib/thread/qmutex/CMakeLists.txt

Source group: `group-016013-e30d5973fa0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/thread/qmutex/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qmutex` in this test directory.
- **Important symbols/config**: Single entry `tst_qmutex`.
- **Dependencies**: Depends on local build convention that outputs test executable with this name.
- **Integration role**: Keeps source tree clean when running Qt autotests locally/in CI.
- **Risks**: If build output name changes, generated binaries may start showing up as untracked files.
- **Study notes**: Confirms this directory is for a standalone test target named `tst_qmutex`.

## `sources/desktop/qtbase/tests/auto/corelib/thread/qmutex/CMakeLists.txt`
- **Purpose**: Defines build configuration for the `tst_qmutex` autotest.
- **Important symbols/config**:
  - Conditional standalone setup: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qmutex ...)`.
  - Source: `tst_qmutex.cpp`.
  - Link dependency: `Qt::CorePrivate`.
- **Dependencies**: Qt test infrastructure, Qt Core private APIs, CMake 3.16+ for standalone mode.
- **Integration role**: Registers this mutex behavior/regression test in Qt’s corelib/thread test suite.
- **Risks**: Reliance on `Qt::CorePrivate` can make the test sensitive to private/internal API changes.
- **Study notes**: This is a pure test target; no production library artifact is defined here.

## `sources/desktop/qtbase/tests/auto/corelib/thread/qmutex/tst_qmutex.cpp`
- **Purpose**: Comprehensive behavioral and regression test suite for `QMutex` and `QRecursiveMutex`, including timing semantics, recursive locking, race/deadlock regressions, and stress validation.
- **Important symbols/config**:
  - Test class `tst_QMutex` with slots:
    - Lock API coverage: `tryLock_*`, `try_lock_for_*`, `try_lock_until_*` for recursive and non-recursive cases.
    - Correctness/regression: `tryLockRace`, `tryLockDeadlock`, `tryLockNegative`.
    - Load tests: `stressTest`, `moreStress`, and `lock_unlock_locked_tryLock`.
  - Global/static test state:
    - `normalMutex`, `recursiveMutex`, `lockCount`, semaphores `testsTurn`/`threadsTurn`.
    - Timing constants: `waitTime=100`, platform-specific `systemTimersResolution`.
    - Stress constants: `iterations=100`, `threadCount=10`, pseudo-`one_minute=6000ms`.
  - Regression tags in comments:
    - QTBUG-24795 (timeout overflow behavior)
    - QTBUG-16115 (tryLock deadlock regression)
- **Dependencies**:
  - Qt test/runtime: `QTest`, `QThread`, `QMutex`, `QRecursiveMutex`, `QWaitCondition`, `QSemaphore`, `QElapsedTimer`.
  - Atomics/low-level helpers: `QAtomicInt`, `QBasicAtomicInt`, `QtPrivate::volatilePreIncrement/Decrement`.
  - C++ chrono (`try_lock_for`, `try_lock_until`, `100ms` literal).
- **Integration role**: Validates thread synchronization guarantees and timing contract edges in Qt Core; acts as guardrail against regressions in mutex internals across platforms.
- **Risks**:
  - **Flakiness potential**: timing assertions depend on coarse OS timer resolution and scheduler behavior; mitigated by `systemTimersResolution` slack but still environment-sensitive.
  - **Global shared state**: statics across tests can create hidden coupling if tests are reordered/parallelized.
  - **Long-ish runtime**: stress loops can increase CI variability, especially on overloaded hosts.
- **Study notes**:
  - Two-phase orchestration (`testsTurn`/`threadsTurn`) is key to deterministic inter-thread sequencing in many cases.
  - Distinguishes semantics clearly:
    - non-recursive mutex must fail self-relock attempts,
    - recursive mutex must allow nested relocks by same thread.
  - `tryLockNegative` codifies API contract: negative timeout behaves like blocking `lock()`.

