# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/selected/tst_selected.cpp

Source group: `group-016539-ed888af8d246`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/selected/CMakeLists.txt`

- **Purpose:** Defines the `selected` Qt selftest executable for Qt TestLib argument-selection behavior.
- **Key configuration/symbols:**
  - `qt_internal_add_executable(selected ...)` creates a test binary.
  - `NO_INSTALL` keeps it test-only (not installed as product artifact).
  - `EXCEPTIONS` explicitly enables exception support for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}` places binary in test build dir.
  - `SOURCES tst_selected.cpp` is the sole source.
  - `LIBRARIES Qt::TestPrivate` links private Qt Test internals.
  - `qt_internal_apply_testlib_coverage_options(selected)` applies test coverage instrumentation/options.
- **Dependencies:** Qt internal CMake API and `Qt::TestPrivate` (private, non-stable API surface).
- **Integration role:** Registers one selftest node in QtBase’s `testlib/selftests` suite; likely run by CI to validate selection parsing logic.
- **Risks:** Use of private testlib linkage can break with internal refactors; target behavior depends on Qt internal macros/functions.
- **Study notes:** This file is purely wiring; functional intent is in `tst_selected.cpp`.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/selected/tst_selected.cpp`

- **Purpose:** Selftest for QtTest’s command-line test selection, especially robustness when selection args include non-existent test functions/data tags.
- **Important symbols/configuration:**
  - `class tst_Selected : public QObject` with slots: `pass`, `fail`, `xfail`, `xpass`, plus shared `_data` providers.
  - `pass_data()` defines `mode` rows for multiple assertion families (`QVERIFY2`, `QCOMPARE`, `QCOMPARE_LT/LE/GT/GE/NE/EQ`).
  - `fail_data()` / `xfail_data()` / `xpass_data()` reuse `pass_data()` to keep mode matrix identical.
  - `xfail()` and `xpass()` use `QEXPECT_FAIL(..., Abort)` to force expected-failure semantics.
  - `messages()` emits warning/debug/critical/info via Qt logging and `QTestLog` private API; marked deliberately unexercised.
  - `QTEST_MAIN_WRAPPER(...)` mutates `argv` before setup, appending:
    - valid selectors: `pass:verify`, `fail:less`, `xfail:differ`, `xpass:same`
    - invalid function/tag selectors: `excell`, `fail:seriously`, `surprise:greater`
- **Dependencies:**
  - Public Qt Test + Qt Core (`QTest`, `QObject`, app bootstrap).
  - Private header `<private/qtestlog_p.h>` for internal logging hooks.
  - MOC integration via `#include "tst_selected.moc"`.
- **Integration role:** Regression guard in Qt TestLib selftests, ensuring parser state (function list + data tags) remains correct after bad selectors.
- **Risks:**
  - Tight coupling to command-line parsing internals and wrapper macro behavior.
  - `Qt::TestPrivate` + private headers are intentionally unstable.
  - `QEXPECT_FAIL(..., Abort)` changes control flow; misuse could hide assertion-path regressions.
- **Study notes:**
  - Core test intent is the wrapper-injected mixed-valid/invalid selector list, not just assertion correctness.
  - Data-driven mode table is designed to exercise many assertion macros under identical selection mechanics.

