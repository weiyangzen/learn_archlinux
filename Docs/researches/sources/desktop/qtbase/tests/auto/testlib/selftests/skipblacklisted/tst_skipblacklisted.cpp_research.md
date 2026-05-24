# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/skipblacklisted/tst_skipblacklisted.cpp

Source group: `group-016545-6e7b41986167`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/skipblacklisted/BLACKLIST`

**Purpose**
- Defines blacklist entries for the `skipblacklisted` selftest, so matching test functions/data rows are skipped when `-skipblacklisted` is active.

**Important symbols/configuration**
- `[blacklisted]` + `*`: blacklist all invocations of test function `blacklisted`.
- `[blacklistedData:blacklisted 1]` + `*`: blacklist data row named `blacklisted 1` for function `blacklistedData`.
- `[blacklistedData:blacklisted 2]` + `*`: blacklist data row named `blacklisted 2` for function `blacklistedData`.
- `*` entries act as wildcard conditions (applies broadly, not tied to specific platform tags here).

**Dependencies**
- Consumed by Qt Test blacklist parsing logic at runtime.
- Depends on exact function/data-row naming in `tst_skipblacklisted.cpp`.

**Integration role**
- Serves as external test control input to verify skip behavior without changing test code.

**Risks**
- Name drift between blacklist section labels and test/data names will silently stop skipping intended cases.
- Broad wildcard `*` can hide failures if used accidentally in non-selftest contexts.

**Study notes**
- This file is intentionally minimal and aggressive to validate “skip all blacklisted entries” behavior.

---

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/skipblacklisted/CMakeLists.txt`

**Purpose**
- Builds the `skipblacklisted` selftest executable in Qt’s internal test infrastructure.

**Important symbols/configuration**
- `qt_internal_add_executable(skipblacklisted ...)`
  - `NO_INSTALL`: test binary is not installed.
  - `EXCEPTIONS`: enables exception support for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`.
  - `SOURCES tst_skipblacklisted.cpp`.
  - `LIBRARIES Qt::Test`.
- `qt_internal_apply_testlib_coverage_options(skipblacklisted)`: applies coverage-related testlib options.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`, coverage helper).
- Qt Test module target `Qt::Test`.

**Integration role**
- Registers/produces the binary used by selftest runs that validate blacklist skipping semantics.

**Risks**
- Reliance on internal Qt CMake functions means tighter coupling to qtbase build system internals.
- Missing/incorrect linkage to `Qt::Test` would break test framework macros/runtime.

**Study notes**
- This is a focused test target; no extra helper sources or custom compile definitions are introduced here.

---

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/skipblacklisted/tst_skipblacklisted.cpp`

**Purpose**
- Selftest that proves `-skipblacklisted` causes blacklisted test functions and blacklisted data rows to be skipped.

**Important symbols/configuration**
- Test class: `tst_SkipBlacklisted : QObject` with slots:
  - `pass()`: `QVERIFY(true)` baseline passing case.
  - `blacklisted()`: calls `QFAIL(...)`; should never execute if skipping works.
  - `blacklistedData()`: fetches `testdata` and compares to `2`.
  - `blacklistedData_data()`: defines rows `"blacklisted 1"`, `"should pass"`, `"blacklisted 2"`.
- `QTEST_MAIN_WRAPPER(...)`:
  - Injects `-skipblacklisted` into `argv` before test setup.
  - Ensures this binary always runs in “skip blacklisted” mode for the selftest scenario.

**Dependencies**
- Qt Test APIs/macros: `QTest`, `QVERIFY`, `QFAIL`, `QFETCH`, `QCOMPARE`, `QTest::addColumn`, `QTest::newRow`.
- MOC integration via `#include "tst_skipblacklisted.moc"`.

**Integration role**
- Acts as executable validation of blacklist parsing + runtime skipping behavior against the companion `BLACKLIST` file.

**Risks**
- Test intent depends on blacklist file content and exact row/function names.
- If argument-injection behavior in `QTEST_MAIN_WRAPPER` changes, selftest semantics could shift.
- The intentionally failing `blacklisted()` is a sentinel; if not skipped, test fails immediately (by design).

**Study notes**
- Good pattern for negative-path selftests: include deliberately failing code paths that must be bypassed.
- Data-driven rows demonstrate selective skipping inside a single test function, not only whole-function skipping.

