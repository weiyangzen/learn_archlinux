# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/extendedcompare/tst_extendedcompare.cpp

Source group: `group-016516-90b0951041d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/extendedcompare/CMakeLists.txt`

- **Purpose**: Builds the `extendedcompare` selftest executable for Qt TestLib comparison macros.
- **Important configuration**:
  - `qt_internal_add_executable(extendedcompare ...)`
  - `NO_INSTALL`: test binary is not installed.
  - `EXCEPTIONS`: enables exception support for this test target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps test artifact in build-tree test output.
  - `SOURCES tst_extendedcompare.cpp`
  - `LIBRARIES Qt::Test`
  - `qt_internal_apply_testlib_coverage_options(extendedcompare)`: applies internal coverage instrumentation/settings for TestLib selftests.
- **Dependencies**: Qt internal CMake API + `Qt::Test`.
- **Integration role**: Wires this test into QtBase’s `testlib/selftests` pipeline; acts as one focused binary validating extended compare behavior.
- **Risks / notes**:
  - Uses Qt internal CMake helpers, so it is tightly coupled to Qt’s build system conventions.
  - Behavior of coverage options depends on broader CI/build configuration.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/extendedcompare/tst_extendedcompare.cpp`

- **Purpose**: Verifies `QCOMPARE_*` and `QTRY_COMPARE_*_WITH_TIMEOUT` behavior across primitive, pointer, enum, and custom types, including temporary lifetime and deferred state changes.
- **Important symbols**:
  - `COMPARE_WITH_TYPE(...)`: macro dispatching by `QTest::ComparisonOperation`.
  - `MyClass`: custom comparable type with full relational operators.
  - `ClassWithPointerGetter`: returns `MyClass*` from a static backing array to exercise pointer comparisons and temporary lifetime behavior.
  - `ClassWithDeferredSetter`: async mutation via `QTimer::singleShot` for timeout-retry compare macros.
  - `generateData<T>()` and `executeComparison<T>()`: reusable data setup and operation dispatch.
  - `toString(...)` overloads for `int*`, `MyClass`, `MyClass*`, `ClassWithDeferredSetter`: improves failure diagnostics.
  - `tst_ExtendedCompare` slots: data+test pairs for ints/floats/doubles/pointers/null/enums/custom types plus two behavior-specific checks.
- **Configuration/data flow**:
  - `initTestCase_data()` registers `QTest::ComparisonOperation` and defines per-operation rows (`EQ/NE/LT/LE/GT/GE`).
  - Each `*_data()` adds `lhs/rhs` columns with rows: equal, less-than, greater-than.
  - Tests fetch global `operation` and local `lhs/rhs`, then run the corresponding compare macro.
- **Dependencies**:
  - `QTest` framework and compare macros.
  - `QtCore/QTimer` for deferred mutation.
  - Qt meta-type system (`qRegisterMetaType`).
- **Integration role**:
  - Selftest coverage for extended comparison API surface and diagnostics path in Qt TestLib.
  - Helps ensure consistent behavior of typed compare macros and retry-with-timeout semantics.
- **Risks / edge cases**:
  - Timeout-based test (`100ms` deferred set, `300ms` timeout) can be timing-sensitive under heavy CI load.
  - Pointer-order assumptions rely on static array element address ordering and object lifetime rules.
  - `ComparisonOperation::CustomCompare` and `ThreeWayCompare` are largely excluded/minimally exercised here.
  - Comment in temporary-object test mentions output validation (`MyClass(-1)`), but this file itself does not parse output; that check may rely on higher-level selftest harness behavior.
- **Study notes**:
  - Good reference for QtTest idioms: global data columns (`QFETCH_GLOBAL`), templated test data generators, and custom `toString` hooks.
  - Demonstrates how diagnostic formatting is integral to testing compare failures, especially for pointers/custom types.


