# Research: sources/desktop/qtbase/tests/auto/corelib/thread/qthread/tst_qthread.cpp

Source group: `group-016020-ef964c8fd544`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/thread/qthread/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qthread` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qthread`.
- **Dependencies:** None (Git metadata behavior only).
- **Integration role:** Keeps build artifacts from polluting version control for this specific auto-test target.
- **Risks:** If test binary name changes, stale artifacts may start showing up in `git status`.
- **Study notes:** Verify naming alignment with `qt_internal_add_test(tst_qthread ...)` in CMake.

## `sources/desktop/qtbase/tests/auto/corelib/thread/qthread/BLACKLIST`
- **Purpose:** Marks known problematic test cases on specific platforms/configurations.
- **Important symbols/config:** Section `[wait3_slowDestructor]` blacklisted on `windows-10`.
- **Dependencies:** Qt test blacklist mechanism used by CI/test harness.
- **Integration role:** Prevents known flaky/failing scenario from failing full test runs on Windows 10.
- **Risks:** Can hide regressions if issue is fixed but blacklist remains; scope is narrow (single test+platform), which is good.
- **Study notes:** Correlates directly with `tst_QThread::wait3_slowDestructor()` timing-sensitive destructor/finished-signal behavior.

## `sources/desktop/qtbase/tests/auto/corelib/thread/qthread/CMakeLists.txt`
- **Purpose:** Defines build setup for the `tst_qthread` auto test.
- **Important symbols/config:**
  - Standalone guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ...`
    - sets `cmake_minimum_required(3.16)`, `project(...)`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qthread ...)`
    - `SOURCES tst_qthread.cpp`
    - `LIBRARIES Qt::TestPrivate`
- **Dependencies:** Qt build internals and private Qt Test APIs (`Qt::TestPrivate`).
- **Integration role:** Allows this test to build both inside QtBase and as standalone test build.
- **Risks:** Reliance on private test internals can break with internal API refactors.
- **Study notes:** `Qt::TestPrivate` signals use of non-public helpers (e.g., emulation detection internals).

## `sources/desktop/qtbase/tests/auto/corelib/thread/qthread/tst_qthread.cpp`
- **Purpose:** Comprehensive behavioral/regression test suite for `QThread` lifecycle, waiting semantics, event loops, thread adoption, termination, and newer APIs (`QThread::create`, QoS).
- **Important symbols/config:**
  - Main test object: `tst_QThread` with many `private slots` test cases.
  - Timing constants: `one_minute`, `five_minutes`.
  - Helper classes:
    - `Current_Thread`, `Simple_Thread`, `Exit_Thread`, `Quit_Thread`, `Terminate_Thread`, `Sleep_Thread`.
    - Native-thread bridge: `NativeThreadWrapper` (pthread / `_beginthreadex`).
    - Dispatcher test: `DummyEventDispatcher`.
    - Wait/timing helpers: `Waiting_Thread`, `WaiterThread` (inside `multiThreadWait()`), `QLatch`, `QDeadlineTimer`.
    - API regression helpers for destruction/termination races (`WaitToRun_Thread`, local structs/classes).
  - Platform/feature gates:
    - `Q_OS_ANDROID` skips for terminate behavior.
    - ASAN-related skips for termination tests.
    - Windows-specific tolerance/paths (`QWinEventNotifier`, wait timing tolerances, high thread count).
  - Notable API coverage:
    - `currentThreadId/currentThread/isRunning/isFinished/setPriority/setStackSize/start/quit/exit/exec/sleep`.
    - Adopted/native thread behavior and finished-signal delivery.
    - Multi-thread wait deadline correctness (`multiThreadWait_data/multiThreadWait`).
    - Race regressions (`destroyFinishRace`, `startFinishRace`, thread-id reuse QTBUG-96846).
    - `QThread::create` with move-only args, refs, member function pointers, exception propagation at construction.
    - `requestInterruption`, `qualityOfService`, binding-list cleanup internals.
- **Dependencies:**
  - Public Qt Core/Test: `QThread`, `QObject`, `QTimer`, `QSemaphore`, `QWaitCondition`, `QEventLoop`, `QSignalSpy`, `QTest`.
  - Private Qt internals: `qlatch_p.h`, `qobject_p.h`, `qthread_p.h`, emulation detector private header.
  - OS APIs: pthread (Unix), Win32 thread APIs.
  - C++ std: chrono literals, thread sleep, unique_ptr/array utilities.
- **Integration role:** Acts as a corelib conformance/regression safety net for thread semantics across platforms and edge cases; validates both public contracts and some internal invariants.
- **Risks:**
  - High timing sensitivity (timeouts, ms-level comparisons) can cause CI flakiness under load/virtualization.
  - Platform-conditional skips reduce coverage in Android/ASAN/Windows scenarios.
  - Uses private internals (`QThreadPrivate`, `QObjectPrivate`) that may need maintenance with internal refactors.
  - Stress/race tests can be nondeterministic and hard to debug when failing.
- **Study notes:**
  - Read in clusters: basic lifecycle tests, adopted-thread tests, wait/deadline tests, destruction/termination regressions, `create()` API tests, QoS.
  - `multiThreadWait()` is the most intricate timing model; understand barrier/semaphore choreography before modifying.
  - `wait3_slowDestructor()` and blacklist entry are linked; this is a key known unstable path on Windows 10.
  - Internal invariant checks (`bindingStatus`, pending object list cleanup) imply this file also guards subtle ownership/binding cleanup behavior.

