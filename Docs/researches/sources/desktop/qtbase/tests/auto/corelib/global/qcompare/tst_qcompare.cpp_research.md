# Research: sources/desktop/qtbase/tests/auto/corelib/global/qcompare/tst_qcompare.cpp

Source group: `group-015076-8aea12ed15d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qcompare/CMakeLists.txt`

- **Purpose**: Declares and wires the `tst_qcompare` auto test target for Qt Core global comparison utilities.
- **Important configuration**:
  - Conditional standalone bootstrap:
    - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets `cmake_minimum_required(3.16)`, defines project, and loads `Qt6BuildInternals` with `STANDALONE_TEST`.
  - Registers test via `qt_internal_add_test(tst_qcompare SOURCES tst_qcompare.cpp)`.
- **Dependencies**:
  - Qt build internals CMake package for standalone test mode.
  - Qt test infrastructure macro `qt_internal_add_test`.
- **Integration role**:
  - Entry point connecting this test source to Qt’s automated test pipeline in both in-tree and standalone contexts.
- **Risks**:
  - Build fragility if `Qt6BuildInternals` layout/components change.
  - Minimum CMake version and standalone assumptions may diverge from CI/toolchain defaults.
- **Study notes**:
  - This file is minimal by design; most behavior is in `tst_qcompare.cpp`.
  - Key insight is dual-mode execution (in-Qt-tree vs standalone test package).

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qcompare/tst_qcompare.cpp`

- **Purpose**: Comprehensive conformance/regression test for Qt ordering types and 3-way comparison APIs (`Qt::partial_ordering`, `Qt::weak_ordering`, `Qt::strong_ordering`, legacy `QPartialOrdering`, `qCompareThreeWay`, `QCOMPARE_3WAY`), including interop with C++20 `std::*_ordering`.
- **Important symbols and test surfaces**:
  - Test class: `tst_QCompare` (`Q_OBJECT`, `private slots` test cases).
  - Legacy compatibility:
    - `legacyPartialOrdering()` validates old `QPartialOrdering` constants/relations and literal `0` comparisons.
    - `legacyConversions()` checks convertibility between Qt/legacy/std ordering types.
  - ABI/representation checks:
    - `stdQtBinaryCompatibility()` asserts size/value compatibility between Qt and std ordering objects (with libstdc++/Qt version guard).
  - Modern ordering semantics:
    - `partialOrdering()`, `weakOrdering()`, `strongOrdering()` exhaustively assert relational behavior and `is_eq`-family predicates.
  - C++20 `<=>` behavior:
    - `threeWayCompareWithLiteralZero()` verifies result typing and semantics for `0 <=> ordering` / `ordering <=> 0`.
  - Conversion lattice:
    - `conversions()` checks implicit/explicit equivalence across Qt ordering families and Qt↔std mixed comparisons.
  - Overload lookup portability:
    - `is_eq_overloads()` ensures unqualified `is_eq`/`is_lt` etc. are non-ambiguous with std orderings.
  - Custom type integration:
    - `StringWrapper` defines `comparesEqual`/`compareThreeWay` friends and uses `Q_DECLARE_WEAKLY_ORDERED` plus non-noexcept cross-type variant.
    - `compareThreeWay()` validates `qCompareThreeWay` noexcept propagation and runtime results for custom, builtin, enum, and pointer/wrapper types.
  - Regression coverage:
    - `unorderedNeqLiteralZero()` checks `unordered != 0` semantics (QTBUG-127759).
  - Macro-level assertion helper:
    - `compare3WayHelper()` + `compare3WayMacro()` validate `QCOMPARE_3WAY` for both Qt and std ordering expected values.
  - Harness: `QTEST_MAIN(tst_QCompare)`.
- **Dependencies**:
  - QtCore `QtCompare` API and internal ordering conversion helpers (`QtOrderingPrivate::*` used by tests).
  - QtTest framework (`QVERIFY`, `QCOMPARE_EQ`, `QCOMPARE_3WAY`, `QSKIP`).
  - Optional C++20 library support gated by `__cpp_lib_three_way_comparison` and `<compare>`.
  - Standard library traits/utilities (`std::is_same_v`, `std::is_convertible_v`, `std::array`, `std::declval`).
- **Integration role**:
  - Acts as a guardrail for source/binary compatibility and behavior parity between Qt comparison abstractions and C++20 standard ordering semantics.
  - Protects porting path from legacy Qt comparison APIs toward standard three-way comparison.
- **Risks / fragility points**:
  - Feature-gated sections can reduce effective coverage on non-C++20 toolchains.
  - Representation checks are sensitive to stdlib implementation/version differences (explicit libstdc++ condition already present).
  - Reliance on internal helper namespace (`QtOrderingPrivate`) may require test updates if internals are refactored.
  - Deprecated raw-pointer comparison paths are conditionally compiled; future deprecation removal can require test reshaping.
- **Study notes**:
  - Read in this order for quickest model: `strongOrdering/weakOrdering/partialOrdering` → `conversions` → `compareThreeWay` → `compare3WayMacro`.
  - Key conceptual axis: ordering category semantics (`unordered` vs `equivalent`/`equal`) and how they map across Qt and std.
  - Regression anchor worth remembering: literal-zero inequality behavior for unordered comparisons (QTBUG-127759).

