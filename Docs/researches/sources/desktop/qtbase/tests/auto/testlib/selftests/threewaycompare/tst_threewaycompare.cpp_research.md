# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/threewaycompare/tst_threewaycompare.cpp

Source group: `group-016554-512daac34c04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/threewaycompare/CMakeLists.txt`

- **Purpose:** Defines the `threewaycompare` selftest executable for Qt TestLib three-way comparison behavior.
- **Important configuration:**
  - `qt_internal_add_executable(threewaycompare ...)` with `NO_INSTALL`, `EXCEPTIONS`, and local `OUTPUT_DIRECTORY`.
  - Single source file: `tst_threewaycompare.cpp`.
  - Links against `Qt::Test`.
  - `qt_internal_apply_testlib_coverage_options(threewaycompare)` enables testlib coverage instrumentation/settings.
- **Dependencies:** Qt internal CMake API and `Qt::Test`.
- **Integration role:** Registers/builds this selftest as part of qtbase auto testlib selftests.
- **Risks:** Uses Qt-internal CMake functions; portability outside Qt’s internal build system is low.
- **Study notes:** Coverage options call indicates this test contributes to framework-level behavior validation, not just feature correctness.

### `sources/desktop/qtbase/tests/auto/testlib/selftests/threewaycompare/tst_threewaycompare.cpp`

- **Purpose:** Exercises `QCOMPARE_3WAY` across many operand categories and ordering types (`Qt::*_ordering` and `std::*_ordering` where available).
- **Important symbols/configuration:**
  - `MyClass`: custom comparable type via `comparesEqual`, `compareThreeWay`, `Q_DECLARE_STRONGLY_ORDERED(MyClass)`.
  - `ClassWithPointerGetter`: RAII helper manipulating `arrayOfMyClassValues` to test pointer/temporary-object comparisons.
  - `QTest::toString(const int* const&)`, `toString(const MyClass&)`, `toString(const MyClass*)`: custom diagnostics for failure messages.
  - `tst_ThreeWayCompare` slots:
    - Data/exec pairs for ints, floats, doubles, pointers, nullptr, registered/unregistered enums, custom type.
    - Mirrors for both Qt and std ordering categories.
    - `checkComparisonForTemporaryObjects()` and `checkWeakComparison()` add focused edge-case checks.
  - `#ifdef __cpp_lib_three_way_comparison` gates most logic on C++20 three-way-comparison support.
- **Dependencies:** `QTest`, `QtCore/qcompare.h`, `QDateTime`, `QUrl`, C++ comparison category types, Qt meta-object (`Q_OBJECT`, `QTEST_MAIN`).
- **Integration role:** Selftest coverage for TestLib’s three-way comparison assertion machinery, including category interoperability and type-specific behaviors.
- **Risks:**
  - If `__cpp_lib_three_way_comparison` is absent, most checks are compiled out, reducing effective coverage.
  - Global mutable state (`arrayOfMyClassValues`) in temporary-object tests can be fragile and harder to reason about.
  - `typeName<OrderingType>()` has no explicit fallback return for unexpected `OrderingType`; safe in current usage, brittle if expanded.
- **Study notes:**
  - Read `QCOMPARE_3WAY` implementation to interpret expected-order semantics in generated rows.
  - `checkWeakComparison()` is useful for understanding weak-ordering edge behavior with `QUrl` and `QDateTime`.
  - This file is a good map of how Qt expects custom types to integrate with three-way comparisons and test diagnostics.

