# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicstransform/tst_qgraphicstransform.cpp

Source group: `group-016732-0e1f9929bf19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicstransform/CMakeLists.txt`

### Purpose
Defines the `tst_qgraphicstransform` Qt auto-test target and makes it build both inside Qt’s full build and as a standalone test project.

### Important symbols / configuration
- Guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` initializes standalone mode only when not already in Qt’s internal test/build context.
- Standalone setup:
  - `cmake_minimum_required(VERSION 3.16)`
  - `project(tst_qgraphicstransform LANGUAGES CXX)`
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test target:
  - `qt_internal_add_test(tst_qgraphicstransform ...)`
  - Sources: `tst_qgraphicstransform.cpp`
  - Link libs: `Qt::Gui`, `Qt::Widgets`

### Dependencies
- Qt build internals (`Qt6BuildInternals`, standalone test component).
- Runtime/test linkage on Graphics/View-related classes from `Qt::Gui` and `Qt::Widgets`.

### Integration role
This file is the build-system entry point that registers the test into Qt’s auto-test suite and ensures the test can also be compiled externally.

### Risks
- Uses Qt internal CMake API (`qt_internal_add_test`), so portability outside Qt’s expected build tooling is limited.
- Standalone behavior depends on build flags (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`); mis-set flags can change config path.

### Study notes
- Good example of Qt test dual-mode CMake pattern (in-tree vs standalone).
- Minimal target definition; almost all test behavior is in the C++ source.

---

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicstransform/tst_qgraphicstransform.cpp`

### Purpose
Validates `QGraphicsTransform` implementations (`QGraphicsScale`, `QGraphicsRotation`) across 2D and 3D scenarios, including default state, origin handling, arbitrary axes, and numeric stability.

### Important symbols / configuration
- Test class: `tst_QGraphicsTransform` with slots:
  - `scale()`
  - `rotation()`
  - `rotation3d_data()` / `rotation3d()`
  - `rotation3dArbitraryAxis_data()` / `rotation3dArbitraryAxis()`
- Helper conversion:
  - `transform2D(const QGraphicsTransform&)` applies transform to `QMatrix4x4` then converts to `QTransform`.
- Numeric comparison helpers:
  - `fuzzyCompareNonZero`, tolerant `fuzzyCompare(float,float)`,
  - `fuzzyCompareAsFloat(const QTransform&, const QTransform&)`,
  - `fuzzyCompare(const QMatrix4x4&, const QMatrix4x4&)`.
- Data-driven test setup:
  - `QTest::addColumn`, `QTest::newRow`, `QFETCH`.
  - Exhaustive angle sweep `0..360`.
- Meta type:
  - `Q_DECLARE_METATYPE(Qt::Axis)`.
- Test runner:
  - `QTEST_MAIN(tst_QGraphicsTransform)`.

### Dependencies
- Qt Test framework (`QTest`, QCOMPARE/QVERIFY/QVERIFY2).
- Graphics transform APIs (`QGraphicsScale`, `QGraphicsRotation`, `QGraphicsTransform`).
- Math/geometry types (`QMatrix4x4`, `QTransform`, `QVector3D`, `QPointF`).

### Integration role
Acts as regression coverage for graphics-view transform math, especially conversion paths between 4x4 and 2D transforms and behavior differences between mathematically correct 3D rotation and `QTransform` conventions.

### Risks
- Precision-sensitive assertions rely on custom tolerances; future numeric/storage changes may cause fragile failures.
- Notes a semantic mismatch: `QTransform` Y-axis rotation convention differs from mathematical 3D rotation (special correction in expected result).
- Some checks around null axis reuse previously computed `t` without reapplying after angle/origin updates; intent seems to verify no-effect behavior but can be easy to misread.
- NaN angle case (`setAngle(qQNaN())`) expects identity-like mapping for sampled point; behavior could vary if NaN handling changes internally.

### Study notes
- `scale()` highlights projective effects when non-zero Z origin is projected to 2D (`m33` involvement).
- `rotation3d()` and `rotation3dArbitraryAxis()` are strong references for expected 3D->2D projection behavior in Qt.
- Useful pattern: compare `QGraphicsRotation` output to independently built `QMatrix4x4` expectation, then convert/projection and fuzzy-compare.

