# Research: sources/desktop/qtbase/tests/auto/corelib/thread/qsemaphore/tst_qsemaphore.cpp

Source group: `group-016019-7006ba5abe6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/thread/qsemaphore/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qsemaphore` in this test directory.
- **Important symbols/config**: Single entry: `tst_qsemaphore`.
- **Dependencies**: Depends on build output naming matching `qt_internal_add_test(tst_qsemaphore ...)`.
- **Integration role**: Keeps generated test binaries out of source control during local/CI builds.
- **Risks**: If binary naming changes, stale artifacts may stop being ignored.
- **Study notes**: Confirms this directory is for a standalone Qt autotest target with conventional naming.

### `sources/desktop/qtbase/tests/auto/corelib/thread/qsemaphore/BLACKLIST`
- **Purpose**: Disables a specific test case on a specific platform.
- **Important symbols/config**:
  - Test function scope: `[tryAcquireWithTimeout]`
  - Platform: `macos`
- **Dependencies**: Qt test blacklist mechanism (platform-conditional test exclusion).
- **Integration role**: Stabilizes CI by skipping known-problematic timeout-sensitive test on macOS.
- **Risks**: Can mask real regressions on macOS if left indefinitely; needs periodic reevaluation.
- **Study notes**: Strong signal that timeout timing assertions are flaky or behaviorally divergent on macOS.

### `sources/desktop/qtbase/tests/auto/corelib/thread/qsemaphore/CMakeLists.txt`
- **Purpose**: Defines build logic for the `tst_qsemaphore` autotest.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
  - Bootstrap for standalone test builds via `Qt6BuildInternals` + `STANDALONE_TEST`
  - Test target: `qt_internal_add_test(tst_qsemaphore SOURCES tst_qsemaphore.cpp)`
- **Dependencies**: CMake ≥ 3.16 (for standalone path), Qt internal test infrastructure.
- **Integration role**: Enables this test to compile both in-tree (Qt build) and standalone test mode.
- **Risks**: Uses Qt internal CMake API (`qt_internal_add_test`), so external consumers cannot treat it as stable public API.
- **Study notes**: Minimal harness; all behavioral coverage is concentrated in `tst_qsemaphore.cpp`.

### `sources/desktop/qtbase/tests/auto/corelib/thread/qsemaphore/tst_qsemaphore.cpp`
- **Purpose**: Comprehensive behavioral/concurrency test suite for `QSemaphore`, including classic API, timeout behavior, starvation edge cases, RAII helper, and C++ standard-style compatibility methods.
- **Important symbols/config**:
  - Test class: `tst_QSemaphore` with slots:
    - `acquire`, `multiRelease`, `multiAcquireRelease`, `tryAcquire`
    - `tryAcquireWithTimeout(_data)`, `tryAcquireWithTimeoutStarvation`
    - `tryAcquireWithTimeoutForever(_data)`, `producerConsumer`, `raii`, `stdCompat`
  - Helper thread types: `ThreadOne`, `ThreadN`, local thread classes in specific tests.
  - Timing tolerance in timeout test: `fuzz = 50 + timeout/20`, macro `FUZZYCOMPARE`.
  - Negative-timeout semantics coverage: `-1` and `INT_MIN` treated as “forever”.
  - Producer/consumer stress constants:
    - `BufferSize=4096`, `ProducerChunkSize=3`, `ConsumerChunkSize=7`, `DataSize=...`
    - Global semaphores: `freeSpace(BufferSize)`, `usedSpace`.
  - RAII type under test: `QSemaphoreReleaser` (`cancel`, move assignment behavior).
  - std compatibility methods: `try_acquire`, `try_acquire_for`, `try_acquire_until`.
  - `QTEST_MAIN(tst_QSemaphore)`.
- **Dependencies**:
  - Qt test/framework: `QTest`, `QVERIFY`, `QCOMPARE`, data-driven rows.
  - Qt core/threading: `QSemaphore`, `QThread`, `QElapsedTimer`, `QCoreApplication`.
  - C++ chrono literals and steady clock.
- **Integration role**:
  - Validates semaphore correctness under single/multi-permit and multi-thread contention.
  - Guards API contract details (blocking/timeout semantics, negative timeout behavior, RAII release semantics, std-like API parity).
  - Acts as regression suite for corelib threading behavior.
- **Risks**:
  - Time-based assertions can be flaky under scheduling jitter/load (already evidenced by macOS blacklist).
  - Uses shared statics/globals (`semaphore`, `buffer`, `freeSpace`, `usedSpace`), increasing coupling between tests if future edits break test isolation.
  - `QTest::qSleep(1)` synchronization assumptions are fragile on slow/oversubscribed systems.
- **Study notes**:
  - Starvation test is specifically checking finite timeout does not become indefinite under competing consumer loop.
  - Producer/consumer block is both correctness and throughput-style stress test with chunked acquire/release patterns.
  - RAII and std-compat tests indicate newer API surface beyond classic Qt semaphore calls.

