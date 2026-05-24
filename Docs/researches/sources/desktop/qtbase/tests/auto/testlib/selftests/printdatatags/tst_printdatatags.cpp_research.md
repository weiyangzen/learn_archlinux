# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/printdatatags/tst_printdatatags.cpp

Source group: `group-016536-6411fe0f987c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/printdatatags/CMakeLists.txt`

**Purpose**
Defines the `printdatatags` selftest executable in QtBase testlib selftests.

**Important symbols / configuration**
- `qt_internal_add_executable(printdatatags ...)`
  - `NO_INSTALL`: test binary is build-only.
  - `EXCEPTIONS`: enables exception support for this test target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps output local to this test build dir.
  - `SOURCES tst_printdatatags.cpp`
  - `LIBRARIES Qt::Test`
- `qt_internal_apply_testlib_coverage_options(printdatatags)`: applies Qt testlib coverage-related flags/settings.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`, coverage helper).
- `Qt::Test` module.

**Integration role**
Part of Qt’s testlib selftest suite; this target validates behavior of data-tag printing mode from the test runner side.

**Risks**
- Internal Qt CMake helpers are not stable public API; external reuse would be brittle.
- Coverage option macro may alter compile/link flags in ways that differ from normal app builds.

**Study notes**
- Minimal, single-purpose target definition.
- Build script intentionally mirrors Qt selftest conventions (non-installed binary + testlib coverage).

---

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/printdatatags/tst_printdatatags.cpp`

**Purpose**
Implements a selftest that exercises QTest data-tag enumeration/printing behavior (`-datatags`).

**Important symbols / configuration**
- Test class: `tst_PrintDataTags : QObject` with `Q_OBJECT`.
- Test slots:
  - `a_data()` + `a()`
  - `b()`
  - `c_data()` + `c()`
- Data setup via QTest data-driven API:
  - `QTest::addColumn<int>(...)`
  - `QTest::newRow("...") << ...`
- `QTEST_MAIN_WRAPPER(...)` customizes startup:
  - Copies `argv` to `std::vector<const char*>`.
  - Appends `"-datatags"` argument.
  - Rewrites `argc/argv` before `QTEST_MAIN_SETUP()`.
- Includes generated MOC file: `#include "tst_printdatatags.moc"`.

**Dependencies**
- `#include <QTest>` (Qt Test framework).
- Qt meta-object system (`Q_OBJECT`, MOC generation).
- C++ standard library `std::vector` used in wrapper block.

**Integration role**
A self-contained regression/behavior test ensuring testlib can list/print data tags for data-driven test functions. The forced `-datatags` flag guarantees this mode is tested regardless of external runner arguments.

**Risks**
- Row names include subtle formatting case (`"data tag a1 "` has trailing space) that can expose output-format edge cases; also fragile if output normalization changes.
- Test bodies are empty by design; value is in runner output behavior, so failures may be tied to harness/output parsing rather than assertions.
- Argument rewriting uses `const_cast<char**>` over vector storage; safe in this immediate scope but sensitive to wrapper macro expectations.

**Study notes**
- `b()` has no `_data` companion, likely intentional to verify mixed data/non-data test listing behavior.
- Multiple rows in `c_data()` (`c1/c2/c3`) provide broader tag coverage.
- Good specimen for understanding QTest CLI-driven behavior tests (as opposed to assertion-heavy unit tests).

