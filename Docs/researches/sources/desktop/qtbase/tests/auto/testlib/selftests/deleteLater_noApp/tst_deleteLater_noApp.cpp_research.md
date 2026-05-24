# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/deleteLater_noApp/tst_deleteLater_noApp.cpp

Source group: `group-016511-e8c0e2070d2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/deleteLater_noApp/CMakeLists.txt`

**Purpose**
- Defines the `deleteLater_noApp` selftest executable in Qt TestLib’s selftests suite.
- Ensures the test is built as an app-less test binary using `tst_deleteLater_noApp.cpp`.

**Important symbols / configuration**
- `qt_internal_add_executable(deleteLater_noApp ...)`
- `NO_INSTALL`: test binary is not installed.
- `EXCEPTIONS`: enables exception support for this target.
- `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps output local to current build dir.
- `LIBRARIES Qt::Test`: links against Qt Test module.
- `qt_internal_apply_testlib_coverage_options(deleteLater_noApp)`: applies coverage-related flags/settings for testlib runs.

**Dependencies**
- Build-system macros from Qt’s internal CMake infrastructure.
- Qt Test target `Qt::Test`.
- Source file `tst_deleteLater_noApp.cpp`.

**Integration role**
- Build glue for a specific regression/self-behavior test in `tests/auto/testlib/selftests`.
- Connects this test to common Qt test coverage instrumentation.

**Risks**
- Heavy reliance on internal Qt CMake macros means portability outside Qt’s build system is low.
- Behavior of coverage options is implicit (macro-defined elsewhere), so debugging build flag effects may require tracing internal CMake modules.

**Study notes**
- This file is minimal and declarative; most behavior is in the C++ test and in shared Qt CMake macros.


### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/deleteLater_noApp/tst_deleteLater_noApp.cpp`

**Purpose**
- Verifies QTest behavior when no `QCoreApplication`/`qApp` exists: `deleteLater()` events should not be flushed between test functions or at test process exit.

**Important symbols / configuration**
- `tst_DeleteLater_noApp` test class with three private slots:
  - `qtestLibShouldNotFlushDeleteLaterBetweenTests_setup()`
  - `qtestLibShouldNotFlushDeleteLaterBetweenTests_check()`
  - `qtestLibShouldNotFlushDeleteLaterOnExit()`
- `ToBeDeleted` helper `QObject`:
  - Destructor flips a referenced `bool` to `true`, used as deletion signal.
- Static state:
  - `deletedBetweenTests` and `deletedOnExit` flags track unexpected deferred deletion processing.
- `DeleteChecker` global object:
  - Destructor calls `qFatal(...)` if `deletedOnExit` became true, catching unwanted flushing at shutdown.
- `QTEST_APPLESS_MAIN(tst_DeleteLater_noApp)`:
  - Runs test without creating a Qt application object.

**Dependencies**
- Qt Core: `QObject`, `QCoreApplication` include present (for context around app-less behavior).
- Qt Test: `<QTest>`, `QVERIFY`, `QTEST_APPLESS_MAIN`.
- MOC integration via `#include "tst_deleteLater_noApp.moc"` due to `Q_OBJECT`.

**Integration role**
- Selftest guarding TestLib internals: ensures framework does not process deferred deletions when event loop/app object is unavailable.
- Helps prevent regressions where test framework lifecycle code accidentally flushes posted events in app-less mode.

**Risks**
- Uses global mutable static flags; ordering assumptions are deliberate but fragile if test harness lifecycle semantics change.
- `DeleteChecker` enforces behavior at process teardown; teardown-order differences could make failures subtle.
- Negative assertion test: only proves “not flushed” under this setup; does not exercise all event-dispatch paths.

**Study notes**
- The two-phase “setup/check” pattern is key: schedule `deleteLater()` first, then assert non-deletion in next slot.
- The exit-path check is implemented outside test slots via global destructor to observe post-test shutdown behavior.

