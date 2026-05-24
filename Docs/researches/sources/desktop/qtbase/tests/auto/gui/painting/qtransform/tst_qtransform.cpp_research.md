# Research: sources/desktop/qtbase/tests/auto/gui/painting/qtransform/tst_qtransform.cpp

Source group: `group-016256-062f33cbbbe5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qtransform/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qtransform`.
- **Important symbols/config**: Single entry `tst_qtransform`.
- **Dependencies**: None.
- **Integration role**: Keeps build artifacts for this test out of source control.
- **Risks**: Minimal; if binary name changes, stale artifacts may stop being ignored.
- **Study notes**: Confirms expected test target name used by build config.

## FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qtransform/CMakeLists.txt`
- **Purpose**: Defines the `tst_qtransform` auto-test target.
- **Important symbols/configuration**:
  - Standalone-test bootstrap when not building inside full Qt (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - `qt_internal_add_test(tst_qtransform ...)` with source `tst_qtransform.cpp`.
  - Links `Qt::Gui`.
  - Conditionally links `m` on `UNIX AND NOT APPLE AND NOT HAIKU AND NOT INTEGRITY`.
- **Dependencies**: Qt internal CMake API, Qt Gui module, platform math library where needed.
- **Integration role**: Registers this test with Qt’s test infrastructure and ensures platform-specific link completeness.
- **Risks**: Conditional `m` linkage can be easy to miss if platform conditions evolve.
- **Study notes**: Small, standard Qt test CMake pattern; target name matches `.gitignore`.

## FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qtransform/tst_qtransform.cpp`
- **Purpose**: Comprehensive behavioral/regression test suite for `QTransform` mapping, composition, classification (`type()`), inversion, and geometry edge cases.
- **Important symbols/configuration**:
  - Test class `tst_QTransform` with many slots covering:
    - Data-driven mapping tests: `mapping_data`, `mapRect_data`, `mapToPolygon_data`.
    - Core ops: `translate`, `scale`, `transform`, `scalarOps`, `assignments`, `qhash`.
    - Type inference: `types`, `types2_data`, `types2`.
    - Geometry/path correctness: `mapEmptyPath`, `boundingRect`, `controlPointRect`, `mapPathWithPoint`, `mapRectToPolygon`.
    - Inversion robustness: `inverted_data`, `inverted`.
    - Projective/path visibility: `projectivePathMapping`.
    - API regression cases: `quadToQuad` (QTBUG-21329), `mapRectToPolygon` (QTBUG-127723).
  - `Q_DECLARE_METATYPE(QTransform)` and `Q_DECLARE_METATYPE(QTransform::TransformationType)` enable QTest data columns.
  - Entrypoint: `QTEST_APPLESS_MAIN(tst_QTransform)`.
- **Dependencies**: `QTest`, `QTransform`, `QPainterPath`, `QPolygon`, Qt GUI math/geometry types.
- **Integration role**: Guards semantics of transform math used broadly across Qt painting/rendering; catches regressions in classification and mapping APIs.
- **Risks**:
  - Many exact comparisons (`QCOMPARE`) for transformed integer geometry can be brittle across precision/rounding behavior.
  - `inverted()` test is skipped unless `qreal` is `double`, reducing coverage on non-double builds.
  - Near-boundary angle cases (e.g., `-90.00001f`) rely on implementation-specific tolerance behavior.
- **Study notes**:
  - `mapping_data()` is reused by both `mapRect` and `mapToPolygon`, so failures there may fan out.
  - `types()`/`types2()` are key for understanding how Qt categorizes transforms (`TxNone`→`TxProject`) under composition.
  - Regression tests tied to QTBUG IDs indicate historically fragile paths worth extra attention when modifying transform internals.

