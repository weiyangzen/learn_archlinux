# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/verifyexceptionthrown/tst_verifyexceptionthrown.cpp

Source group: `group-016559-31b9b2f21741`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/verifyexceptionthrown/CMakeLists.txt`

**Purpose**
Builds the `verifyexceptionthrown` selftest executable for Qt Test exception-assertion macros.

**Important symbols / configuration**
- `qt_internal_add_executable(verifyexceptionthrown ...)`
- `EXCEPTIONS`: explicitly enables exception support for this target.
- `NO_INSTALL`: test binary is not installed.
- `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: local test output placement.
- `SOURCES`: `tst_verifyexceptionthrown.cpp`
- `LIBRARIES`: `Qt::Test`
- `qt_internal_apply_testlib_coverage_options(verifyexceptionthrown)`: applies Qt testlib coverage instrumentation/options.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`, coverage helper).
- `Qt::Test` module.

**Integration role**
Part of `qtbase` testlib selftests; wires this testcase into Qt’s internal test build so CI can validate exception-related assertion behavior.

**Risks**
- Relies on Qt internal CMake functions (not stable for external consumers).
- Exception behavior depends on toolchain/compiler flags; this target forces exceptions but broader environment still matters.

**Study notes**
- This CMake file is minimal but intentionally sets `EXCEPTIONS`, matching the test source’s heavy `#ifndef QT_NO_EXCEPTIONS` branching.

---

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/verifyexceptionthrown/tst_verifyexceptionthrown.cpp`

**Purpose**
Self-validates Qt Test macros for exception assertions:
- `QVERIFY_THROWS_EXCEPTION`
- `QVERIFY_THROWS_NO_EXCEPTION`
- Deprecated compatibility macro `QVERIFY_EXCEPTION_THROWN` (guarded by `QT_DEPRECATED_SINCE(6, 3)`).

**Important symbols / configuration**
- Compile-time gating: almost all test slots exist only under `#ifndef QT_NO_EXCEPTIONS`.
- Custom exception types:
  - `MyBaseException`
  - `MyDerivedException : MyBaseException, std::domain_error` (tests multiple inheritance / mixed hierarchy).
- Test object: `tst_VerifyExceptionThrown` with `private slots` for pass/fail scenarios.
- `QTEST_MAIN(tst_VerifyExceptionThrown)` + MOC include.

**Dependencies**
- `#include <QTest>` for test framework/macros.
- Standard exception headers/classes (`<stdexcept>`, `std::exception`, `std::runtime_error`, etc.).
- Qt deprecation warning push/pop macros around old API checks.

**Integration role**
Covers semantic correctness of Qt Test exception assertions across:
- primitive/non-std throwables (`int`, `float`, `bool`, `std::string`)
- std exception hierarchy
- user-defined hierarchy
- no-throw expectations
- deliberate mismatch/failure paths.

This is a **selftest**, so intentional failures are part of validating diagnostic behavior.

**Risks**
- If exceptions are disabled (`QT_NO_EXCEPTIONS`), test coverage is effectively removed.
- Some tests intentionally fail; running this like a normal unit test without selftest harness expectations can look “broken.”
- Catch blocks in some fail tests (`testFailInt`, `testFailStdString`) are there to contain thrown values; behavior expectations depend on macro internals and failure handling format.

**Study notes**
- Good reference for expected type-matching behavior: exact type vs base-type acceptance.
- Shows Qt’s transition path: new `QVERIFY_THROWS_EXCEPTION` plus deprecated macro compatibility checks for pre-6.3 users.

