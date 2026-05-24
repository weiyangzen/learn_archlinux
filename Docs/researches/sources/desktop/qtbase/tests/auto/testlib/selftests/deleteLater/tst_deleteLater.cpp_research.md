# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/deleteLater/tst_deleteLater.cpp

Source group: `group-016510-b2377be8e24b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/deleteLater/CMakeLists.txt`

### Purpose
Defines a Qt self-test executable `deleteLater` for validating QTestLib behavior around deferred QObject deletion.

### Important symbols / configuration
- `qt_internal_add_executable(deleteLater ...)`
  - `NO_INSTALL`: test binary is not installed.
  - `EXCEPTIONS`: enables exception support for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps test artifact in build dir.
  - `SOURCES tst_deleteLater.cpp`: single test source file.
  - `LIBRARIES Qt::Test`: links Qt Test framework.
- `qt_internal_apply_testlib_coverage_options(deleteLater)`: applies internal coverage instrumentation/options for testlib runs.

### Dependencies
- Qt internal CMake API (`qt_internal_add_executable`, coverage helper).
- `Qt::Test` module.

### Integration role
Part of `qtbase/tests/auto/testlib/selftests`; this target is a focused regression/self-check for QTest infrastructure behavior, not app/runtime functionality.

### Risks
- Uses internal Qt CMake functions; portability outside Qt’s build system is low.
- Behavior of coverage options depends on broader test infrastructure configuration.

### Study notes
- This file is pure build wiring; semantics of the test are entirely in `tst_deleteLater.cpp`.
- Useful as a minimal pattern for single-file Qt selftests.

---

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/deleteLater/tst_deleteLater.cpp`

### Purpose
Verifies that QTestLib flushes `QObject::deleteLater()` events:
1. between test functions, and
2. at test process exit.

### Important symbols / configuration
- `class tst_DeleteLater : public QObject` with three private slots:
  - `qtestLibShouldFlushDeleteLaterBetweenTests_setup()`
  - `qtestLibShouldFlushDeleteLaterBetweenTests_check()`
  - `qtestLibShouldFlushDeleteLaterOnExit()`
- `class ToBeDeleted : public QObject`
  - Destructor sets a referenced `bool` flag; used as deletion proof.
- Static flags:
  - `deletedBetweenTests`
  - `deletedOnExit`
- `DeleteChecker` global static:
  - Destructor calls `qFatal(...)` if `deletedOnExit` is still false.
  - Forces validation after test execution during static teardown.
- `QTEST_MAIN(tst_DeleteLater)`:
  - Generates main and runs via QTest harness.

### Dependencies
- `QtCore/QCoreApplication` (event-loop/application context via QTEST_MAIN chain).
- `QTest` macros/framework (`QVERIFY`, `QTEST_MAIN`).
- `QObject::deleteLater()` deferred deletion semantics.

### Integration role
Acts as a selftest for the test framework itself. It checks lifecycle/event processing guarantees that other tests rely on (cleanup between tests and shutdown cleanup).

### Risks
- Relies on static/global destruction ordering assumptions for final check.
- Sensitive to event-loop flushing behavior; failures may indicate harness timing/lifecycle regressions rather than product logic regressions.
- Uses global mutable state (`static bool`), so test ordering assumptions are implicit (setup/check naming suggests intended order).

### Study notes
- The “between tests” check is a two-step pattern: schedule delete in one test, assert side effect in next.
- The “on exit” check intentionally avoids per-test assertion and instead validates at process teardown through a global destructor.
- Good reference when studying how Qt selftests validate framework-level cleanup guarantees.

