# Research: sources/desktop/qtbase/tests/auto/corelib/global/qcomparehelpers/tst_qcomparehelpers1.cpp

Source group: `group-015077-5184e12af412`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/global/qcomparehelpers/CMakeLists.txt`

- **Purpose:** Defines the `tst_qcomparehelpers` Qt auto-test targets, including a second variant compiled with C++23 when supported.
- **Important symbols/config:**
  - `qt_internal_add_test(tst_qcomparehelpers ...)`
  - `QTEST_THROW_ON_FAIL`, `QTEST_THROW_ON_SKIP` enforced via `DEFINES`
  - `NO_BATCH` set (linked to `QTBUG-121815`)
  - Optional `tst_qcomparehelpers_cpp23` target with `CXX_STANDARD 23`, `CXX_STANDARD_REQUIRED OFF`
  - C++23 target gated out on `MACOS`, `VXWORKS`, and Linux `aarch64`, and requires CMake `>=3.20`
- **Dependencies:** `Qt::TestPrivate`; standalone test bootstrap via `Qt6BuildInternals` when not building inside full Qt tree.
- **Integration role:** Build-system entrypoint coordinating test sources (`tst_qcomparehelpers*.cpp/.h`, `wrappertypes.h`) and environment-specific feature coverage (`std::float16_t` path via C++23 build).
- **Risks/constraints:**
  - Platform/compiler feature skew can silently reduce coverage (fallback to C++17).
  - Conditional exclusions may hide regressions on excluded platforms.
- **Study notes:** Key file for understanding when float16/C++23 comparison coverage is expected versus intentionally skipped.

---

## `sources/desktop/qtbase/tests/auto/corelib/global/qcomparehelpers/tst_qcomparehelpers.cpp`

- **Purpose:** Main test body for Qt comparison helper behavior across custom wrappers and built-in types, including ordering category correctness (`strong`, `weak`, `partial`).
- **Important symbols/config:**
  - Template helpers: `compareImpl`, `compareIntData`, `compareFloatData`, `compareStringData`
  - Compile-time checks: `QTestPrivate::testAllComparisonOperatorsCompile`, `testEqualityOperatorsCompile`
  - Macro-generated dummy types using `Q_DECLARE_*_ORDERED*` and `Q_DECLARE_EQUALITY_COMPARABLE*`
  - Builtin matrix via `testOrderForTypes` overloads (integral/floating/mixed) + `builtinOrder()`
  - Pointer-order checks and deprecation-guarded pointer `compareThreeWay` paths (`QT_DEPRECATED_SINCE(6, 8)`)
- **Dependencies:** `tst_qcomparehelpers.h`, `wrappertypes.h`, Qt Test framework, `QtCore/qcompare.h`, `QtOrderingPrivate::*`, optional `<stdfloat>`.
- **Integration role:** Validates generated operator macros and `Qt::compareThreeWay` semantics for:
  - custom wrapper types
  - mixed-type comparisons
  - NaN/Inf handling
  - optional std three-way interop (`__cpp_lib_three_way_comparison`)
- **Risks/constraints:**
  - Very large translation unit (explicit warning; MinGW object-size pressure).
  - Feature-macro branches can miss runtime paths in some toolchains.
  - Deprecated pointer behavior is still tested but behind guards; future removals can break expectations.
- **Study notes:** This file is the semantic baseline for expected ordering behavior and compile-time comparability guarantees.

---

## `sources/desktop/qtbase/tests/auto/corelib/global/qcomparehelpers/tst_qcomparehelpers.h`

- **Purpose:** Declares the `tst_QCompareHelpers` QObject test class and organizes test slots across multiple `.cpp` files.
- **Important symbols/config:**
  - Hard guard: `#error` if `QTEST_THROW_ON_FAIL` not defined.
  - Private template helpers for shared test-data generation and execution.
  - Slot catalog split between core comparison tests and lexicographical/pair tests.
- **Dependencies:** `QtCore/qcompare.h`, `QtTest/qtest.h`, `QtTest/private/qcomparisontesthelper_p.h`.
- **Integration role:** Contract layer between MOC/QtTest and implementations in `tst_qcomparehelpers.cpp` + `tst_qcomparehelpers1.cpp`; also documents file-splitting rationale for MinGW object size.
- **Risks/constraints:**
  - Declaration/definition drift across two source files can cause link/test registration issues.
  - Private Qt test helper headers imply internal API coupling.
- **Study notes:** Good index of full test surface; start here to map which behaviors are validated where.

---

## `sources/desktop/qtbase/tests/auto/corelib/global/qcomparehelpers/tst_qcomparehelpers1.cpp`

- **Purpose:** Secondary test unit (size split from main `.cpp`) focusing on advanced macro attribute handling, lexicographical compare helpers, pointer/custom-pointer behavior, and pair-comparison ordering propagation.
- **Important symbols/config:**
  - Macro families: `DECLARE_TYPE`, `DECLARE_AUTO_TYPE`, `DECLARE_TYPES_FOR_N_ATTRS`
  - `compareWithAttributes()` validates generated operators across many template-constraint shapes and noexcept/constexpr variants.
  - `AutoComparisonTester` verifies auto return-type deduction maps to correct Qt ordering category.
  - `QtOrderingPrivate::lexicographicalCompareThreeWay(...)` tested for:
    - iterators and raw pointers
    - comparator injection
    - three-way-only, less-than-only, mixed types
    - non-copy-move types
    - custom pointer compare helpers
  - `compareThreeWayForPairs_*` validates nested `std::pair` ordering-category lifting and reversal consistency.
- **Dependencies:** Header declarations from `tst_qcomparehelpers.h`, Qt ordering internals (`QtOrderingPrivate`), Qt string literals, QtTest data-driven APIs.
- **Integration role:** Stress-tests template/macro robustness and generic algorithm behavior not covered by basic wrapper/builtin tests.
- **Risks/constraints:**
  - Heavy macro metaprogramming can mask intent and make failures hard to localize.
  - Internal trait assumptions (`HasCustomCompareThreeWay`, tester traits) may break with internal refactors.
  - Complex cartesian test data for pairs can hide edge omissions despite broad combinations.
- **Study notes:** Critical for understanding Qt’s comparison macro flexibility and lexicographical algorithm contracts beyond simple scalar comparisons.

---

## `sources/desktop/qtbase/tests/auto/corelib/global/qcomparehelpers/wrappertypes.h`

- **Purpose:** Provides fixture wrapper types used by tests to exercise `Q_DECLARE_*` comparison macro generation under realistic and tricky conversion/comparison scenarios.
- **Important symbols/config:**
  - `IntWrapper`: implicit `int` conversion (explicitly noted as reproducing older MSVC bug conditions), strongly ordered.
  - `DoubleWrapper`: partial ordering, including mixed overloads with `IntWrapper` and `double`.
  - `StringWrapper<String>`: case-insensitive weak ordering via `QAnyStringView::compare`; intentionally mixes `noexcept` and non-`noexcept` helpers.
  - Macro usage:
    - `Q_DECLARE_STRONGLY_ORDERED(...)`
    - `Q_DECLARE_PARTIALLY_ORDERED(...)`
    - `Q_DECLARE_WEAKLY_ORDERED(...)`
    - `Q_DECLARE_WEAKLY_ORDERED_NON_NOEXCEPT(...)`
- **Dependencies:** `QtCore/qcompare.h`, `QtCore/qanystringview.h`.
- **Integration role:** Canonical custom types consumed by `tst_qcomparehelpers.cpp` to validate both compile-time operator availability and runtime ordering semantics.
- **Risks/constraints:**
  - Implicit conversions (`IntWrapper`) can trigger ambiguous overload paths in compilers/toolchains.
  - String comparison is case-insensitive by design; tests must align with weak-ordering equivalence expectations.
- **Study notes:** Best place to inspect intended friend `comparesEqual`/`compareThreeWay` patterns for user-defined types integrating with Qt comparison helpers.

