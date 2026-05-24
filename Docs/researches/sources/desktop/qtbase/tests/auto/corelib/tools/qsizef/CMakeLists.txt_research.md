# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qsizef/CMakeLists.txt

Source group: `group-016077-1f73830d465c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### sources/desktop/qtbase/tests/auto/corelib/tools/qsizef/.gitignore
- **Purpose**: Ignores the built test executable `tst_qsizef` in this test directory.
- **Important symbols/config**: Single ignore entry `tst_qsizef`.
- **Dependencies**: Depends on local build artifacts being produced with that binary name.
- **Integration role**: Keeps the Qt source tree clean when building/running this auto test locally.
- **Risks**: If generator/toolchain emits a different binary name or path, artifacts may still appear as untracked files.
- **Study notes**: Minimal file; mainly confirms expected test target naming consistency with CMake target.

### sources/desktop/qtbase/tests/auto/corelib/tools/qsizef/CMakeLists.txt
- **Purpose**: Defines and wires the `tst_qsizef` Qt auto-test target.
- **Important symbols/configuration**:
  - Conditional standalone setup: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target declaration: `qt_internal_add_test(tst_qsizef ...)`.
  - Source: `tst_qsizef.cpp`.
  - Link dependency: `Qt::TestPrivate`.
- **Dependencies**: CMake ≥ 3.16 (for standalone path), Qt build internals, Qt test infrastructure/private helpers.
- **Integration role**: Makes this test runnable both inside full Qt build and in standalone test mode.
- **Risks**: Uses private test library (`Qt::TestPrivate`), so internal API changes can break build/tests across Qt revisions.
- **Study notes**: Good example of Qt’s dual-mode test CMake pattern (in-tree vs standalone).

### sources/desktop/qtbase/tests/auto/corelib/tools/qsizef/tst_qsizef.cpp
- **Purpose**: Validates `QSizeF` semantics and API contracts (comparison behavior, null/fuzzy-null logic, scaling, bounds operations, margins growth/shrink, transpose, structured bindings, and constexpr arithmetic).
- **Important symbols/configuration**:
  - Compile-time include contract check:
    - `#ifdef QVARIANT_H #error ...` enforces `qsize.h` include hygiene.
  - Structured binding type checks:
    - `my_is_same_v` + `CHECK(cvref)` static assertions verify `get<0/1>` cv-ref correctness.
  - Meta-type registration: `Q_DECLARE_METATYPE(QMarginsF)` for data-driven test columns.
  - Numeric edge constant: `qreal_min = std::numeric_limits<qreal>::min()`.
  - Comparison compile checks: `QTestPrivate::testEqualityOperatorsCompile<QSizeF>()` and mixed with `QSize`.
  - Equality/fuzzy behavior checks: `QT_TEST_EQUALITY_OPS`, `qFuzzyCompare`, `qFuzzyIsNull`.
  - Runtime test entry: `QTEST_APPLESS_MAIN(tst_QSizeF)`.
- **Dependencies**:
  - Qt Core types: `QSizeF`, `QSize`, `QMarginsF`.
  - Qt Test framework: `QTest`, private helper `<QtTest/private/qcomparisontesthelper_p.h>`.
  - C++ features: `constexpr`, structured bindings, `std::declval`, `std::numeric_limits`.
- **Integration role**:
  - Guards API/ABI-adjacent behavior of `QSizeF` in QtCore tool types.
  - Serves as regression coverage for float edge cases, mixed-type comparisons, and modern C++ usability (`structuredBinding`, constexpr expressions).
- **Risks**:
  - Floating-point exact `QCOMPARE` on decimals can be brittle if implementation or platform FP behavior shifts.
  - Use of private test helper API may require updates during Qt internal refactors.
  - Expectations around `qreal_min` and fuzzy/null semantics are subtle; behavior changes could cause surprising failures.
- **Study notes**:
  - Distinguishes strict `isNull()` vs tolerance-based `qFuzzyIsNull()` (notably `qreal_min` case differs).
  - `grownBy/shrunkBy` tests explicitly verify inverse relationship.
  - Structured binding tests cover both copy and reference binding mutation effects.
  - `ConstexprTests` confirms constant-expression arithmetic pipeline with `QSize` + `QSizeF` operations.

