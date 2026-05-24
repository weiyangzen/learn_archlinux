# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/skip/CMakeLists.txt

Source group: `group-016544-9b33e80f6920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/skip/CMakeLists.txt`

**Purpose**
- Defines the `skip` selftest executable for Qt TestLib behavior around skipped tests.

**Important symbols/configuration**
- `qt_internal_add_executable(skip ...)`
- `NO_INSTALL`: test binary is build-only, not installed.
- `EXCEPTIONS`: enables exception support for this test target.
- `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps output local to this test build dir.
- `SOURCES tst_skip.cpp`
- `LIBRARIES Qt::Test`
- `qt_internal_apply_testlib_coverage_options(skip)`: applies testlib coverage instrumentation/options.

**Dependencies**
- Build-time Qt internal CMake API (`qt_internal_add_executable`, coverage helper).
- Link dependency on `Qt::Test`.

**Integration role**
- Registers one selftest binary in QtBase’s TestLib selftest suite; validates skip semantics via `tst_skip.cpp`.

**Risks**
- Uses Qt internal CMake functions; portability outside Qt’s own build system is limited.
- Coverage behavior depends on global/project test coverage configuration.

**Study notes**
- This file is minimal and declarative; behavior is mostly in `tst_skip.cpp` plus Qt’s test macros.
- Naming (`skip`) aligns with a focused selftest category.

---

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/skip/tst_skip.cpp`

**Purpose**
- Exercises `QSKIP` behavior in multiple phases:
  - Skip from `_data()` should skip all rows and test body.
  - Skip with empty data function.
  - Skip only one data row during test execution.

**Important symbols/configuration**
- `class tst_Skip : public QObject` with `Q_OBJECT` for Qt meta-object/test slot discovery.
- Private slots:
  - `test_data()` / `test()`
  - `emptytest_data()` / `emptytest()`
  - `singleSkip_data()` / `singleSkip()`
- `QTest::addColumn<bool>("booll")`, `QTest::newRow(...)` for data-driven tests.
- `QSKIP(...)` used in both `_data()` and test body contexts.
- `QFAIL(...)` guards confirm execution should not continue when skipped.
- `QFETCH(bool, booll)` consumes row data.
- `QTEST_MAIN(tst_Skip)` generates `main()`.
- `#include "tst_skip.moc"` integrates MOC output.

**Dependencies**
- `QtCore/QCoreApplication` and `QTest` framework.
- Qt MOC generation due to `Q_OBJECT`.
- Qt test runner conventions (`*_data` pairing and auto-discovery).

**Integration role**
- Part of TestLib selftests: validates runner semantics, reporting, and control flow for skip cases, including per-row skip behavior in data-driven tests.

**Risks**
- Behavior assertions are implicit (expected pass/skip/fail counts) and rely on external selftest harness expectations not shown here.
- Diagnostic string/column typo (`booll`) is harmless but slightly reduces readability.
- Uses `qDebug` in one path; log-output-dependent checks elsewhere could be brittle if formatting changes.

**Study notes**
- Key semantic distinction: `QSKIP` in `_data()` aborts the whole test function setup, while `QSKIP` in test body affects current invocation/row.
- `QFAIL` lines are intentional tripwires to detect regressions in skip control flow.
- Good compact example of Qt’s data-driven test pipeline and skip interaction points.

