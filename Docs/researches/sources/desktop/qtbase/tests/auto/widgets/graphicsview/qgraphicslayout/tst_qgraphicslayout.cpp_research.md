# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicslayout/tst_qgraphicslayout.cpp

Source group: `group-016722-3c0015d235f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicslayout/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qgraphicslayout` in this test directory.
- **Important symbols/configuration**: Single ignore entry `tst_qgraphicslayout`.
- **Dependencies**: None.
- **Integration role**: Keeps local build artifacts out of version control for this auto-test target.
- **Risks**: If binary naming changes, stale artifacts may stop being ignored.
- **Study notes**: Confirms expected test target name aligns with CMake target.

### `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicslayout/CMakeLists.txt`
- **Purpose**: Declares and wires the Qt auto-test `tst_qgraphicslayout`.
- **Important symbols/configuration**:
  - Standalone test bootstrap guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qgraphicslayout ...)`.
  - `SOURCES`: `tst_qgraphicslayout.cpp`.
  - `DEFINES`: `QT_USE_USING_NAMESPACE`.
  - `LIBRARIES`: `Qt::Gui`, `Qt::Widgets`.
- **Dependencies**: Qt build internals + Widgets/Gui modules.
- **Integration role**: Registers this test with Qt’s internal test infrastructure and supports both in-tree and standalone execution.
- **Risks**: Internal macro usage (`qt_internal_add_test`) ties this to Qt’s build system conventions.
- **Study notes**: Minimal, standard Qt test CMake pattern; no custom compile flags beyond namespace define.

### `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicslayout/tst_qgraphicslayout.cpp`
- **Purpose**: Validates `QGraphicsLayout`/`QGraphicsLinearLayout` behavior: size hints, activation/invalidation propagation, parenting, ownership, and custom layout-item integration.
- **Important symbols/configuration**:
  - Test class: `tst_QGraphicsLayout` with slots:
    - `sizeHints`, `compressLayoutRequest`, `automaticReparenting`, `verifyActivate`, `sizeHintOfHiddenLayout`, `invalidate`, `constructors`, `alternativeLayoutItems`, `ownership`.
  - Instrumentation helpers:
    - `FunctionType { SetGeometry, Invalidate }`.
    - `TestGraphicsWidget` counts `QEvent`s and `setGeometry` calls.
    - `TestLayout` counts `setGeometry` and `invalidate`.
    - `clearAllCounters`, `activateAndReset`.
  - Global behavior toggle:
    - `QGraphicsLayout::setInstantInvalidatePropagation(true/false)` in `invalidate()`.
  - Custom/layout variants:
    - `Layout` (minimal `QGraphicsLayout` impl for constructor/margin sanity).
    - `AnimatedLayoutItem` + `AnimatedLayout` (non-widget `QGraphicsLayoutItem` + timeline-driven geometry animation).
    - `CustomLayoutItem`, `CustomGraphicsWidget`, `CustomLayout` for ownership/destruction and parent updates.
  - Test harness macro: `QTEST_MAIN(tst_QGraphicsLayout)`.
- **Dependencies**:
  - QtTest (`QTest`, `QTRY_COMPARE`, message ignore).
  - QtWidgets (`QGraphicsWidget`, `QGraphicsLinearLayout`, `QGraphicsView/Scene`).
  - QtCore (`QMap`, `QSet`, `QTimeLine`, event loop processing).
- **Integration role**:
  - Regression coverage for graphics-view layout engine semantics.
  - Ensures event compression (`LayoutRequest`), correct ancestor-only invalidation, layout activation rules, and safe object ownership/deletion chains.
  - Exercises non-`QGraphicsWidget` layout items to verify extensibility of layout APIs.
- **Risks**:
  - Event-loop/timing sensitivity (`processEvents`, `sendPostedEvents`, `QTRY_COMPARE`, `QTimeLine`) can be flaky on slow/loaded CI.
  - Platform/build-conditional behavior (`ignoreMessage` gated for non-macOS debug) may hide warning-path divergence.
  - Uses `static_cast` in places where type assumptions must hold; malformed test setup could crash.
- **Study notes**:
  - `invalidate()` is the densest behavioral spec; it documents expected propagation and geometry-call counts in multiple scenarios.
  - Ownership tests distinguish layout-owned items vs widget-parent ownership after `setLayout`.
  - `alternativeLayoutItems()` is key for understanding how arbitrary `QGraphicsLayoutItem` objects participate in linear layout geometry.

