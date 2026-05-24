# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/expectfail/tst_expectfail.cpp

Source group: `group-016515-3502d44e4be6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expectfail/CMakeLists.txt`

### Purpose
Defines the `expectfail` selftest executable for Qt TestLib behavior validation, specifically expected-failure semantics.

### Important Symbols / Configuration
- `qt_internal_add_executable(expectfail ...)`
  - `NO_INSTALL`: test binary is build-only, not installed.
  - `EXCEPTIONS`: enables exception support for this test target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps artifact in local test build dir.
  - `SOURCES tst_expectfail.cpp`
  - `LIBRARIES Qt::Test`
- `qt_internal_apply_testlib_coverage_options(expectfail)`: applies Qt TestLib coverage instrumentation/options to this target.

### Dependencies
- Build-system macros from Qt’s internal CMake API (`qt_internal_*`).
- Runtime link dependency: `Qt::Test`.

### Integration Role
This is a selftest node in QtBase’s TestLib validation suite; it compiles the companion test source and ensures coverage settings align with other TestLib selftests.

### Risks / Notes
- Uses internal Qt CMake functions; portability outside Qt’s build system is low.
- Misconfigured coverage options here could skew selftest coverage comparability.

### Study Notes
- This file is minimal glue; most semantics live in `tst_expectfail.cpp`.
- Useful as a template for other internal selftests that need TestLib + coverage hooks.

---

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/expectfail/tst_expectfail.cpp`

### Purpose
Exhaustively validates `QEXPECT_FAIL` / XPASS / XFAIL behavior across:
- `Abort` vs `Continue` modes,
- non-data-driven and data-driven tests,
- `QVERIFY`, `QVERIFY2`, `QCOMPARE`, `QTEST`,
- row-targeted, wrong-row, and all-row expected-failure cases,
- interaction with `QSKIP`.

### Important Symbols / Configuration
- `Q_DECLARE_METATYPE(QTest::TestFailMode)`: enables `TestFailMode` in data tables.
- Test class `tst_ExpectFail` with many `private slots` test cases.
- Shared accounting globals:
  - `casesTested`, `passed`, `failed`, `skipped`.
  - `init()` increments case count per test function invocation.
  - `cleanupTestCase()` prints expected totals for log-side verification.
- Data helpers:
  - `xfailDataDriven_data(bool failOnly)` builds rows with `shouldPass` + `failMode`.
  - `xpassDataDriven_data()` builds `shouldXPass` rows.
- Entry point: `QTEST_MAIN(tst_ExpectFail)`.

### Dependencies
- `QtCore/QCoreApplication`
- `QTest` (macros + data-driven framework)
- Qt meta-object system (`Q_OBJECT`, generated moc include).

### Integration Role
Acts as a behavioral contract test for Qt TestLib internals, guarding regression-prone control-flow semantics:
- expected-failure state lifecycle,
- duplicate `QEXPECT_FAIL` handling,
- abort/continue branching,
- interaction precedence between xfail/xpass and skip/reporting.

### Risks
- Global mutable counters make expectations tightly coupled to exact execution flow; adding/removing test cases requires careful manual counter updates.
- Several tests intentionally rely on “should not be reached” paths; if framework semantics evolve, many assertions may fail simultaneously.
- Comments indicate known visibility limitation (`QVERIFY2` messages not seen in one path), suggesting minor diagnostic gaps.
- Row-name-sensitive logic (`"Fail Abort"`, `"XPass"`, etc.) is brittle to renaming.

### Study Notes
- Good reference for nuanced `QEXPECT_FAIL` semantics:
  - Wrong row name should ignore xfail.
  - Empty row selector applies to all rows in data-driven tests.
  - Calling `QEXPECT_FAIL` twice without clearing state is treated as an error.
  - `XPASS` behavior differs strongly between `Abort` and `Continue`.
- Combines pass/fail/skip accounting expectations with explicit debug output, making it useful for validating summary-line correctness, not just per-assert behavior.

