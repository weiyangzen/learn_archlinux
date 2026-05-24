# Research: sources/desktop/qtbase/tests/auto/corelib/thread/qthreadonce/tst_qthreadonce.cpp

Source group: `group-016021-569a302b737e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/thread/qthreadonce/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qthreadonce` in this test directory.
- **Important config:** Single ignore entry: `tst_qthreadonce`.
- **Dependencies:** None.
- **Integration role:** Keeps local/build artifacts out of source control for this specific autotest.
- **Risks:** If build output name changes, ignore rule may become stale.
- **Study notes:** Confirms the directory is intended to produce a standalone executable test target.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/thread/qthreadonce/CMakeLists.txt`
- **Purpose:** Defines how the `tst_qthreadonce` autotest is built.
- **Important symbols/configuration:**
  - Conditional standalone setup for non-Qt-internal builds:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qthreadonce LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test target via `qt_internal_add_test(tst_qthreadonce ...)`.
  - Sources: `qthreadonce.cpp`, `tst_qthreadonce.cpp`.
  - Library link: `Qt::TestPrivate`.
- **Dependencies:** Qt build internals and Qt test private APIs.
- **Integration role:** Wires the local helper implementation (`qthreadonce.*`) and test cases into Qt’s autotest infrastructure.
- **Risks:** Use of `Qt::TestPrivate` means dependence on non-public test internals.
- **Study notes:** This is a focused unit test package, not production library code.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/thread/qthreadonce/qthreadonce.cpp`
- **Purpose:** Implements one-time execution control (`QOnceControl`) used by `Q_ONCE`/`QSingleton` in tests.
- **Important symbols/configuration:**
  - Global lock: `Q_GLOBAL_STATIC(QRecursiveMutex, onceInitializationMutex)`.
  - Internal flags: `MustRunCode`, `MustUnlockMutex`.
  - Control state machine in `QBasicAtomicInt`:
    - `0` = uninitialized
    - `1` = initialization in progress
    - `2` = initialized
  - Constructor:
    - Fast path: if `loadAcquire() == 2`, return without locking.
    - Slow path: lock mutex, attempt `testAndSetAcquire(0, 1)`, mark first runner.
  - Destructor:
    - If code not completed (`mustRunCode()` still set), rollback `1 -> 0`.
    - Else commit initialized `1 -> 2`.
    - Unlock mutex when held.
  - `done()` clears `MustRunCode`.
- **Dependencies:** `qplatformdefs.h`, local `qthreadonce.h`, `QRecursiveMutex`, atomic primitives.
- **Integration role:** Core behavior that the test suite stress-tests for single-thread/multi-thread/nesting/reentry/exception scenarios.
- **Risks:**
  - Single global recursive mutex can serialize unrelated one-time initializations.
  - Correctness depends on strict `done()` usage and RAII lifetime behavior.
  - Reentrancy semantics are intentionally weak/undefined in tests.
- **Study notes:** Exception safety is achieved by destructor rollback from state `1` to `0` when initialization aborts.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/thread/qthreadonce/qthreadonce.h`
- **Purpose:** Declares `QOnceControl`, `Q_ONCE` macro, and `QSingleton<T>` helper.
- **Important symbols/configuration:**
  - `QOnceControl` public API: constructor, destructor, `mustRunCode()`, `done()`.
  - `Q_ONCE` macro:
    - Creates function-scope static atomic guard initialized to `0`.
    - Uses a `for` loop with `QOnceControl` to run block at most once.
    - Guard name uniquified with `__LINE__`.
  - `QSingleton<T>`:
    - Holds `_q_value` and `_q_guard`.
    - `value()` initializes via `QOnceControl`, allocates `new T()`.
    - Local static `Destructor cleanup(_q_value)` deletes singleton at shutdown.
- **Dependencies:** Qt global and atomic headers.
- **Integration role:** Provides macro/template primitives exercised by `tst_qthreadonce.cpp`.
- **Risks:**
  - `_q_value`/`_q_guard` are POD-like fields; correctness assumes proper static storage initialization patterns.
  - Macro-based control flow can be surprising during debugging or if used in complex scopes.
- **Study notes:** `Q_ONCE` and `QSingleton` are tightly coupled through `QOnceControl` semantics rather than C++11 `std::call_once`.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/thread/qthreadonce/tst_qthreadonce.cpp`
- **Purpose:** Autotest suite validating one-time initialization behavior across threading and edge cases.
- **Important symbols/configuration:**
  - Test class `tst_QThreadOnce` with slots:
    - `sameThread`, `multipleThreads`, `nesting`, `reentering`, optional `exception`.
  - `initTestCase()` skips on ARM-on-x86 emulation (`QTBUG-94737`) due to flakiness.
  - `SingletonObject` tracks constructor runs via static `runCount`.
  - `IncrementThread` synchronizes start using two `QSemaphore`s; executes `Q_ONCE`, increments per-thread counters, touches `QSingleton`.
  - Repeated-test guard pattern (`static bool executedOnce`) prevents rerunning scenarios dependent on static once state.
  - Exception test checks rollback/retry behavior: first call throws, second succeeds without rethrow.
- **Dependencies:** `QTest`, `QThread`, `QSemaphore`, `QWaitCondition`, `QMutex`, `QCoreApplication`, private `qemulationdetector_p.h`, local `qthreadonce.h`.
- **Integration role:** Regression and behavior contract validation for local once/singleton implementation under concurrency.
- **Risks:**
  - Heavy use of static state makes tests order-sensitive and intentionally one-shot.
  - Reentrancy case explicitly marked undefined (`count == 1 || count == WantedRecursions`), so outcome is nondeterministic by design.
  - Platform-conditional thread count (`VxWorks` 20 vs others 100) may hide scale-related issues on constrained targets.
- **Study notes:** The suite validates both correctness (`run once`) and failure recovery (`exception` path resets guard), which maps directly to `QOnceControl` destructor logic.

