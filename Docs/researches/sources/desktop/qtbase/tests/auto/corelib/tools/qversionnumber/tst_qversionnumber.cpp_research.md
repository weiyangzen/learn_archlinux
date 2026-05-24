# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qversionnumber/tst_qversionnumber.cpp

Source group: `group-016085-4990465506cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qversionnumber/CMakeLists.txt`

- **Purpose**: Defines the `tst_qversionnumber` Qt auto-test target for `QVersionNumber`.
- **Important symbols/configuration**:
  - Conditional standalone bootstrap:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qversionnumber ...)`
    - Source: `tst_qversionnumber.cpp`
    - Link dependency: `Qt::TestPrivate`
- **Dependencies**: Qt build internals (`Qt6BuildInternals`) for standalone mode; Qt test private APIs via `Qt::TestPrivate`.
- **Integration role**: Hooks this test into Qt’s internal test harness and allows both in-tree and standalone test builds.
- **Risks**:
  - Reliance on private test infrastructure (`Qt::TestPrivate`) can break with internal test API changes.
  - Build-path behavior differs between standalone vs full-Qt builds; misconfigured flags may hide build issues.
- **Study notes**:
  - This file is minimal but important for understanding how Qt dual-path test builds are wired.
  - Useful exemplar of `qt_internal_add_test` pattern in QtBase tests.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qversionnumber/tst_qversionnumber.cpp`

- **Purpose**: Comprehensive behavioral and API-compatibility test suite for `QVersionNumber` parsing, comparison, normalization, iteration, serialization, move semantics, and runtime Qt version reporting.
- **Important symbols/configuration**:
  - Test class: `tst_QVersionNumber : QObject` with many `private slots` (Qt Test cases).
  - Shared data providers:
    - `singleInstanceData()` for construction/parsing/string/null fixtures.
    - `comparisonData()` for relational semantics (`ordering`, `compareResult`, `isPrefix`, `common`).
  - Macro/runtime hooks:
    - `QTEST_APPLESS_MAIN(tst_QVersionNumber)`
    - `qRegisterMetaType<QList<int>>()` in `initTestCase()`
    - `QT_TEST_ALL_COMPARISON_OPS`, `QT_TEST_EQUALITY_OPS`
  - Compatibility guards:
    - `#if QT_DEPRECATED_SINCE(6, 4)` tests deprecated overloads.
    - `#ifdef Q_COMPILER_REF_QUALIFIERS` tests rvalue-qualified behavior.
- **Dependencies**:
  - Public Qt APIs: `QVersionNumber`, `QLibraryInfo`, `QDataStream`, `QStringView`, `QLatin1String`.
  - Qt Test framework: `<QTest>`.
  - Private test helper: `<QtTest/private/qcomparisontesthelper_p.h>`.
  - C++ std: `<limits>`, type traits/algorithms usage.
- **Integration role**:
  - Acts as regression net for `QtCore` version-number semantics.
  - Verifies overload behavior across string types and deprecated signatures, protecting source/binary compatibility expectations in Qt 6 transition areas.
  - Validates `QLibraryInfo::version()` coherence with `qVersion()` and compile-time major version.
- **Risks**:
  - Heavy dependence on exact parsing edge cases and suffix index values can make behavior changes noisy/failing even if intentional.
  - Uses private test helper headers; internal Qt test refactors may require updates.
  - Some assertions are sensitive to API contract subtleties (null vs zero-segment normalization semantics), easy to misinterpret during refactors.
- **Study notes**:
  - Key behavioral contracts encoded here:
    - Parsing stops at first non-version suffix; returns suffix start index.
    - `normalized()` trims trailing zero segments.
    - Prefix/common-prefix semantics are segment-structural, not string-based.
    - Comparison result stores signed arithmetic deltas (not only `-1/0/1`) for many cases.
  - The dataset is intentionally broad (negative values, large numbers, malformed tokens, Unicode edge case `u"1.0ı"`), making this file a practical spec reference for `QVersionNumber` behavior.

