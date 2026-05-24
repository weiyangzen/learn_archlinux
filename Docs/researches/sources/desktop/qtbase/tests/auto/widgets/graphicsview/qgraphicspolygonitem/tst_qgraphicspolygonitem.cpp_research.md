# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicspolygonitem/tst_qgraphicspolygonitem.cpp

Source group: `group-016727-1386e96eb361`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicspolygonitem/.gitignore`

- **Purpose**: Ignores the built test executable `tst_qgraphicspolygonitem` in this test directory.
- **Important symbols/configuration**: Single ignore entry: `tst_qgraphicspolygonitem`.
- **Dependencies**: None at runtime; affects Git working tree behavior only.
- **Integration role**: Keeps local/build artifact noise out of source control for this specific autotest target.
- **Risks**: If build output name changes, stale binaries may no longer be ignored.
- **Study notes**: Typical per-test `.gitignore` pattern in Qt test folders; useful for confirming expected target name.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicspolygonitem/CMakeLists.txt`

- **Purpose**: Defines build configuration for the `tst_qgraphicspolygonitem` auto test.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, project, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qgraphicspolygonitem ...)`.
  - Source: `tst_qgraphicspolygonitem.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::Widgets`.
- **Dependencies**: Qt build internals and Widgets/Gui modules.
- **Integration role**: Registers this test into Qt’s internal test harness while still supporting standalone test builds.
- **Risks**: Uses `qt_internal_add_test` (internal API), so behavior is tied to Qt’s internal build system conventions.
- **Study notes**: Confirms this is a Widgets/Graphics View unit test, not an app-level sample.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicspolygonitem/tst_qgraphicspolygonitem.cpp`

- **Purpose**: Unit tests for `QGraphicsPolygonItem` API surface and baseline behavior (geometry, containment, fill rule, extension hooks).
- **Important symbols/configuration**:
  - Test class: `tst_QGraphicsPolygonItem` with QtTest slots for each method family.
  - Helper subclass: `SubQGraphicsPolygonItem` exposes protected `extension`, `setExtension`, `supportsExtension`.
  - `Q_DECLARE_METATYPE` registrations for `Qt::FillRule`, `QPainterPath`, and custom extension enum.
  - Entry macro: `QTEST_MAIN(tst_QGraphicsPolygonItem)`.
- **Dependencies**:
  - QtTest (`QTest`, data-driven rows/columns, `QCOMPARE`, `QFETCH`).
  - Graphics/View types (`QGraphicsPolygonItem`, `QGraphicsItem`, `QPainterPath`, `QPen`, `QPolygonF`, `QVariant`).
- **Integration role**: Acts as regression coverage for `QGraphicsPolygonItem` default and simple-setter/getter semantics in Qt Widgets module CI.
- **Risks / gaps**:
  - Coverage is shallow for many behaviors (often only `"null"` row).
  - Several TODO-style comments indicate missing assertions for realistic shape/paint differences.
  - `shape()` and `opaqueArea()` expectations are minimal; may miss geometry regressions.
  - `isObscuredBy()` tested only null-like case, not practical overlap scenarios.
  - Extension tests validate default non-support path but not custom extension implementations.
- **Study notes**:
  - Test intentionally exercises protected virtual hooks via subclass to verify base default behavior.
  - `boundingRect()` test sets pen width `0`, implying expected bounds exclude thick-pen inflation effects.
  - Good file for understanding current *contract baseline*; not sufficient alone to understand rendering correctness.

