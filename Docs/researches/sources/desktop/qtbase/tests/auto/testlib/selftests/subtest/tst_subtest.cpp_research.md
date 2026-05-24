# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/subtest/tst_subtest.cpp

Source group: `group-016552-538ca94e6f4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/subtest/CMakeLists.txt`

**Purpose**
- Defines the `subtest` selftest executable for Qt TestLib under `qtbase/tests/auto/testlib/selftests`.

**Important symbols/configuration**
- `qt_internal_add_executable(subtest ...)`
- `NO_INSTALL`: keeps this test target out of install artifacts.
- `EXCEPTIONS`: enables exception support for this test binary.
- `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: writes test binary to the local build dir.
- `SOURCES tst_subtest.cpp`
- `LIBRARIES Qt::Test`: links against Qt Test framework.
- `qt_internal_apply_testlib_coverage_options(subtest)`: applies Qt-internal coverage instrumentation/options for testlib runs.

**Dependencies**
- Qt’s internal CMake API (`qt_internal_add_executable`, `qt_internal_apply_testlib_coverage_options`).
- `Qt::Test` target from Qt Test module.

**Integration role**
- Registers and configures a focused selftest binary used to validate TestLib/subtest behavior, wired into Qt’s internal auto-test build/test pipeline.

**Risks**
- Uses Qt-internal CMake functions; portability outside Qt’s build system is low.
- Coverage behavior depends on internal helper semantics not visible here.

**Study notes**
- Treat this as build glue: behavior under test is in `tst_subtest.cpp`.
- If reproducing externally, replace internal helpers with standard `add_executable`/`target_link_libraries` equivalents.

---

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/subtest/tst_subtest.cpp`

**Purpose**
- Selftest for Qt Test execution semantics around test lifecycle hooks, data-driven subtests, repeated failures/skips, and current test/data-tag reporting.

**Important symbols/configuration**
- `#undef QTEST_THROW_ON_FAIL` and `#undef QTEST_THROW_ON_SKIP`: forces legacy non-throw behavior expected by this test.
- Test class: `tst_Subtest : QObject` with:
  - Lifecycle slots: `initTestCase`, `cleanupTestCase`, `init`, `cleanup`.
  - Test cases: `test1`, `test2_data`/`test2`, `test3_data`/`test3`, `multiFail`, `multiSkip`.
- `logNames(...)` logs `QTest::currentTestFunction()` and `QTest::currentDataTag()` to verify context visibility during each phase.
- Data setup via `table_data()`:
  - Adds column `str` (`QString`)
  - Rows: `data0/1/2` -> `hello0/1/2`
- `test2`:
  - `QFETCH(QString, str)`
  - Compares against incrementing expected `hello%N` using `static int count`.
- `test3`:
  - Intentionally compares all rows to `"hello0"`; expected to fail on second/third row.
- `multiFail`:
  - `QTest::ThrowOnFailDisabler`
  - Repeats `QFAIL(...)` 10 times, then one more `QFAIL(...)` to test reporting/count semantics.
- `multiSkip`:
  - `QTest::ThrowOnSkipDisabler`
  - Same pattern with `QSKIP(...)`.
- Entry: `QTEST_MAIN(tst_Subtest)` and moc include.

**Dependencies**
- QtCore: `QCoreApplication`, `QDebug`, `QString`.
- Qt Test: `QTest`, macros (`QTEST_MAIN`, `QFETCH`, `QCOMPARE`, `QFAIL`, `QSKIP`), disablers (`ThrowOnFailDisabler`, `ThrowOnSkipDisabler`).

**Integration role**
- Acts as a behavioral regression probe for TestLib internals:
  - Hook execution context reporting.
  - Data-driven test row handling.
  - Failure/skip repetition and aggregate counting behavior.

**Risks**
- `static int count` in `test2` makes row-order assumptions explicit; could be brittle if execution order changes.
- Relies on specific throw/skip behavior toggles (`#undef` and disablers); framework behavior changes could invalidate expected outcomes.
- Debug-log-dependent checks (if parsed by external harness) can be sensitive to formatting or timing changes.

**Study notes**
- This file intentionally contains failing/skipping paths; failures are part of expected selftest behavior, not necessarily regressions.
- Focus on semantics under test: per-row execution, lifecycle context, and how repeated `QFAIL/QSKIP` contributes to reported totals.

