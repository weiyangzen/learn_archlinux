# Research: sources/desktop/qtbase/tests/auto/corelib/global/qkeycombination/tst_qkeycombination.cpp

Source group: `group-015084-2dcb003c41a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qkeycombination/.gitignore`
- **Purpose**: Ignores the generated test binary `tst_qkeycombination` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qkeycombination`.
- **Dependencies**: Depends on build output naming convention used by Qt test target.
- **Integration role**: Keeps local/CI build artifacts out of version control for this specific test.
- **Risks**: If executable name changes, stale artifacts may stop being ignored.
- **Study notes**: Minimal file; useful only for artifact hygiene.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qkeycombination/CMakeLists.txt`
- **Purpose**: Defines build configuration for the `tst_qkeycombination` auto test.
- **Important symbols/config**:
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qkeycombination ...)`
    - source: `tst_qkeycombination.cpp`
    - link: `Qt::TestPrivate`.
- **Dependencies**: Qt build internals, Qt test infrastructure, private test library API.
- **Integration role**: Registers this unit test in QtBase’s test suite while also allowing standalone test builds.
- **Risks**:
  - Use of `Qt::TestPrivate` ties test to private APIs that may change across Qt internals.
  - Conditional build logic can fail if standalone/internal flags are mis-set.
- **Study notes**: Standard Qt auto-test CMake pattern with dual-mode build compatibility.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qkeycombination/tst_qkeycombination.cpp`
- **Purpose**: Verifies `QKeyCombination` construction, equality semantics, and `operator|` behavior across modifier/key combinations and edge cases.
- **Important symbols/config**:
  - Test class `tst_QKeyCombination` with slots:
    - `compareCompiles()`
    - `construction()`
    - `operator_eq()`
    - `operator_or()`
  - Helper templates `bitwiseOr(...)` compute expected integer combined values.
  - Compile-time API check: `QTestPrivate::testEqualityOperatorsCompile<QKeyCombination>()`.
  - Equality macro coverage: `QT_TEST_EQUALITY_OPS(...)`.
  - Runtime assertions: `QCOMPARE(...)`.
  - App-less test entry: `QTEST_APPLESS_MAIN(...)`.
  - Regression/overload namespace `QTBUG_126820` validates `|` usability and deprecated `+` path under `QT_DEPRECATED_SINCE(6, 0)`.
- **Dependencies**:
  - QtCore key/modifier enums (`Qt::Key_*`, `Qt::SHIFT`, `Qt::ControlModifier`, etc.).
  - `QKeyCombination` API (`key()`, `keyboardModifiers()`, `toCombined()`).
  - Qt Test framework and private comparison helpers.
- **Integration role**:
  - Guards behavior contract for keyboard shortcut representation in Qt Core global types.
  - Ensures compatibility between legacy modifier aliases (`Qt::CTRL`, `Qt::SHIFT`, `Qt::ALT`) and `Qt::KeyboardModifier` flags.
  - Protects against operator-overload regressions (notably bug-linked `QTBUG_126820` scenario).
- **Risks**:
  - Heavy reliance on enum integer bit patterns (`toCombined()` vs `bitwiseOr`) could become brittle if encoding semantics change.
  - Private helper include (`qcomparisontesthelper_p.h`) may be less stable than public APIs.
  - Coverage is focused on selected keys/modifiers; does not exhaustively test all keyspace/locale-specific behavior.
- **Study notes**:
  - Distinguishes modifier key *codes* (e.g., `Qt::Key_Alt`) from modifier *flags* (`Qt::ALT`/`Qt::AltModifier`), with explicit non-equality tests.
  - Confirms default constructor yields `Key_unknown` + empty modifiers.
  - `operator|` is the intended combinator for modifier+key expressions; `+` is deprecated-gated legacy behavior.

