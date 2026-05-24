# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/differentexec/tst_differentexec.cpp

Source group: `group-016512-b2478ae4a33e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/differentexec/CMakeLists.txt`

**Purpose**
- Defines a Qt selftest executable named `differentexec` for `QtTest` behavior validation.

**Important symbols/configuration**
- `qt_internal_add_executable(differentexec ...)`
  - `NO_INSTALL`: test binary is build-only, not installed.
  - `EXCEPTIONS`: enables exception support for this test target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps output local to the test build dir.
  - `SOURCES tst_differentexec.cpp`: single test source file.
  - `LIBRARIES Qt::Test`: links Qt Test framework.
- `qt_internal_apply_testlib_coverage_options(differentexec)`
  - Applies internal coverage instrumentation/options for testlib selftests.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`, coverage helper).
- `Qt::Test` module.

**Integration role**
- Part of `qtbase/tests/auto/testlib/selftests`, so it validates framework internals/regressions rather than app-level behavior.
- Serves as a focused harness for repeated `qExec` calls across test objects.

**Risks**
- Uses Qt internal CMake functions, so external/non-Qt build environments cannot reuse this verbatim.
- Coverage settings may affect runtime/perf characteristics in CI compared with non-coverage builds.

**Study notes**
- Good minimal example of how Qt selftests are wired: one executable, one source, internal coverage hook.
- `NO_INSTALL` is typical for internal test targets and signals CI-only intent.

---

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/differentexec/tst_differentexec.cpp`

**Purpose**
- Verifies that `QTest::qExec` can be invoked multiple times (including repeated execution on the same test object) while honoring function-name filtering via argv.

**Important symbols/configuration**
- Two test classes:
  - `tst_TestA` with slots: `slotName()` (`QVERIFY(true)`) and `aDifferentSlot()` (`QVERIFY(false)`).
  - `tst_TestB` with slots: `slotName()` (`QVERIFY(true)`) and `aSecondDifferentSlot()` (`QVERIFY(false)`).
- `main()` constructs argv as:
  - `"appName"`, `"slotName"` with `argc = 2`.
  - This targets only test function `slotName`, intentionally excluding failing slots.
- Execution sequence:
  - `QTest::qExec(&testA, argc, argv);`
  - `QTest::qExec(&testA, argc, argv);` (same instance, second run)
  - `QTest::qExec(&testB, argc, argv);` (different class/object)
- `#include "tst_differentexec.moc"` required for `Q_OBJECT` metaobject generation in a cpp-only test.

**Dependencies**
- `<QTest>` and Qt meta-object system (`QObject`, `Q_OBJECT`, moc).
- Relies on `QTest::qExec` semantics for function filtering and repeatability.

**Integration role**
- Selftest aimed at regression detection in testlib execution state handling:
  - Ensures per-run/per-object state does not leak and accidentally execute non-selected slots.
  - Confirms behavior across repeated and cross-class `qExec` calls.

**Risks**
- Return values from `qExec` are ignored; this test assumes failing slots remain unexecuted. If filter behavior regresses subtly, failures might be missed unless outer harness checks process output/exit expectations.
- Hardcoded argv uses function name only; if matching semantics change (exact vs pattern behavior), test intent may shift.
- Using `const_cast<char*>` for string literals is common in legacy argv setup but technically unsafe style if writes occur (not expected here).

**Study notes**
- Intent is encoded by “trap” failing slots: they should never run under correct filtering.
- Repeating `qExec` on same object is the key edge case; this is the differentiator from a standard one-shot QtTest `QTEST_MAIN` flow.

