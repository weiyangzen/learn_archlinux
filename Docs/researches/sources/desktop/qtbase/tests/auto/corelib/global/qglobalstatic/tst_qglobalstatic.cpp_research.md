# Research: sources/desktop/qtbase/tests/auto/corelib/global/qglobalstatic/tst_qglobalstatic.cpp

Source group: `group-015082-cd45da91e9f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qglobalstatic/CMakeLists.txt`

**Purpose**
Defines the `tst_qglobalstatic` Qt auto-test target and enables standalone test build mode when not building inside full Qt.

**Important symbols / configuration**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`: fallback path for out-of-tree test builds.
- `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`: pulls Qt test build internals.
- `qt_internal_add_test(tst_qglobalstatic ...)`: registers the test.
- `EXCEPTIONS`: explicitly enables exception support for this test (required by throw/catch scenarios in source).
- `LIBRARIES`: links `Qt::CorePrivate` and `Qt::TestPrivate`, so test depends on private Qt APIs.

**Dependencies**
- CMake 3.16+ in standalone mode.
- Qt internal build macros (`qt_internal_add_test`).
- Private Qt modules, not just public API.

**Integration role**
Build-system entrypoint for validating `Q_GLOBAL_STATIC` behavior under exception, threading, and lifecycle conditions.

**Risks**
- Reliance on private APIs/macros can be fragile across internal refactors.
- Standalone vs in-tree branching can hide config drift if one path is less exercised.

**Study notes**
- `EXCEPTIONS` here is a key clue: the runtime test suite intentionally validates failed constructors and retries.
- Presence of private libs indicates white-box assertions against internal guard state.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qglobalstatic/tst_qglobalstatic.cpp`

**Purpose**
Comprehensive behavioral test for `Q_GLOBAL_STATIC`, covering initialization state, pointer/operator API, const/volatile types, exception safety, retry semantics, multi-thread contention, and destruction-time behavior.

**Important symbols / configuration**
- `Q_GLOBAL_STATIC` / `Q_GLOBAL_STATIC_WITH_ARGS`: core macros under test.
- `initTestCase()`: raises `RLIMIT_NOFILE` on Unix (except INTEGRITY) to support heavy thread creation.
- `beforeInitialization()`: verifies `.exists()==false` and `.isDestroyed()==false` before first access.
- `api()`: validates conversion, call operator, member access, and assignment through wrapper.
- `constVolatile()`: ensures const/volatile static instantiations behave correctly.
- `ThrowingType`: test type that throws during construction; tracks `constructedCount`/`destructedCount` via `QBasicAtomicInt`.
- `exception()`: checks failed init leaves guard reset (`guard == 0`) and instance non-existent.
- `catchExceptionAndRetry()`: verifies a failed initialization can be retried and eventually succeeds.
- `threadStressTest()`: 200-thread thundering-herd test (122 on INTEGRITY) to validate thread-safe lazy init with repeated constructor throws.
- `afterDestruction()`: registers exit-time destructor checker to ensure global static pointer becomes null after destruction.
- `QTEST_APPLESS_MAIN`: app-less Qt test harness.

**Dependencies**
- Public Qt: `QThread`, `QReadWriteLock`, `QTest`.
- Private Qt test helper: `QtTest/private/qemulationdetector_p.h` for `isRunningArmOnX86()` skip logic.
- Unix system calls: `getrlimit/setrlimit` and `RLIMIT_NOFILE` (conditional).
- Internal access: `QtGlobalStatic::Holder<Q_QGS_throwingGS>::guard` (white-box internal guard check).

**Integration role**
Acts as regression coverage for Qt Core global-static initialization internals, especially correctness under exceptions and high contention; protects against deadlocks, bad guard transitions, and shutdown-order crashes.

**Risks**
- Highly stateful globals (`exceptionControlVar`, `threadStressTestControlVar`) make some tests single-run sensitive; reruns in same process are intentionally skipped.
- Concurrency test has known emulator instability (`QTBUG-91423`) and can mask issues via environment-specific skip.
- White-box assertion on internal `guard` ties test to implementation details, increasing maintenance cost when internals change.
- Large thread count may still be resource-sensitive across CI environments.

**Study notes**
- Design expectation: failed constructor attempts must not mark the static as initialized; next access should retry.
- `constructedCount == controlVar + 1` in stress test captures “N failures then one success” under concurrent race.
- `afterDestruction()` validates nulling semantics of global-static accessor post teardown, guarding against use-after-destroy patterns.

