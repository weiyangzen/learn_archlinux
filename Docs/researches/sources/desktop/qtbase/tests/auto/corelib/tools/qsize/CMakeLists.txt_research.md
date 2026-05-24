# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qsize/CMakeLists.txt

Source group: `group-016076-a3904d7fb6a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/tools/qsize/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qsize` in this test directory.
- **Important symbols/config**: Single entry `tst_qsize`.
- **Dependencies**: None (Git behavior only).
- **Integration role**: Keeps local/CI build artifacts out of source control for this specific test target.
- **Risks**: If binary naming changes, stale artifacts may stop being ignored.
- **Study notes**: Confirms expected target name used by build config (`tst_qsize`).

### `sources/desktop/qtbase/tests/auto/corelib/tools/qsize/CMakeLists.txt`
- **Purpose**: Defines the `tst_qsize` Qt auto-test build target.
- **Important symbols/config**:
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test registration: `qt_internal_add_test(tst_qsize ...)`
  - Source: `tst_qsize.cpp`
  - Link dependency: `Qt::TestPrivate`
- **Dependencies**:
  - CMake >= 3.16 (for standalone mode)
  - Qt internal test infra (`Qt6BuildInternals`, `Qt::TestPrivate`)
- **Integration role**: Connects this unit-test source into Qt’s internal test harness, supporting both in-tree and standalone test builds.
- **Risks**: Uses private Qt test API (`Qt::TestPrivate`), so build behavior may shift with internal refactors.
- **Study notes**: Pattern is standard for Qt auto tests; useful reference for how internal tests are made dual-mode (in-tree + standalone).

### `sources/desktop/qtbase/tests/auto/corelib/tools/qsize/tst_qsize.cpp`
- **Purpose**: Comprehensive correctness/compile-time regression test for `QSize`/`QSizeF` core behaviors.
- **Important symbols/config**:
  - Include guard regression check:
    - `#include <QSize>` followed by `#ifdef QVARIANT_H #error ...`
    - Verifies `qsize.h` does **not** pull `qvariant.h`.
  - Compile-time structured-binding type checks:
    - custom `my_is_same_v`, `CHECK(cvref)` macro with `get<0/1>(std::declval<QSize ...>())`.
  - Test class: `tst_QSize : QObject` with `private slots`.
  - Qt test APIs/macros:
    - `Q_DECLARE_METATYPE(QMargins)`
    - `QTest::addColumn`, `QTest::addRow`, `QFETCH`, `QCOMPARE`
    - `QT_TEST_EQUALITY_OPS`, `QTestPrivate::testEqualityOperatorsCompile<QSize>()`
    - `QTEST_APPLESS_MAIN(tst_QSize)`
  - Constexpr checks in `ConstexprTests` namespace for arithmetic operators.
- **Dependencies**:
  - Qt Core types: `QSize`, `QSizeF`, `QMargins`
  - Qt Test + private helper: `<QTest>`, `<QtTest/private/qcomparisontesthelper_p.h>`
  - C++ features: `constexpr`, structured bindings, `std::array`, `std::declval`
- **Integration role**:
  - Validates API contracts for:
    - equality/inequality
    - setters/getters boundary values (`INT_MIN/INT_MAX`)
    - scaling under aspect-ratio modes and overflow-adjacent cases
    - `expandedTo`, `boundedTo`
    - `grownBy`/`shrunkBy` reversibility with `QMargins`
    - `toSizeF`, `transpose`, structured binding semantics
    - constexpr operator usability
  - Serves as regression net for both runtime behavior and compile-time interface guarantees.
- **Risks**:
  - Heavy reliance on private test helper (`Qt::TestPrivate`) can require maintenance if internals move.
  - Some edge behavior assertions (e.g., zero-size scaling behavior) encode current semantics; intentional upstream behavior changes would break tests.
- **Study notes**:
  - Strong example of mixing compile-time (`static_assert`) and runtime table-driven Qt tests.
  - `grownBy`/`shrunkBy` invertibility assertions are especially useful as invariant-style tests.
  - The `QVARIANT_H` check highlights header hygiene/perf concerns, not just functional correctness.

