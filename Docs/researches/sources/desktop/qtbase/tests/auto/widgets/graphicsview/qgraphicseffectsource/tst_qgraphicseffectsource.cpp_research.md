# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicseffectsource/tst_qgraphicseffectsource.cpp

Source group: `group-016718-416e99ae590a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicseffectsource/CMakeLists.txt`

- **Purpose**: Defines the `tst_qgraphicseffectsource` auto-test target for Qt Widgets/Graphics View effect source behavior.
- **Important configuration/symbols**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets up a local project and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qgraphicseffectsource ...)`.
  - Source file: `tst_qgraphicseffectsource.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**:
  - Qt internal test macros (`qt_internal_add_test`), private Qt modules, and Qt Test infrastructure.
- **Integration role**:
  - Hooks this test into QtBase’s automated test suite, with support for both in-tree Qt builds and standalone test execution.
- **Risks/fragility**:
  - Reliance on private APIs/libs means potential churn when internals change.
  - Build behavior depends on Qt build-mode variables.
- **Study notes**:
  - The private library linkage signals this test validates internal behavior, not only public API contracts.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicseffectsource/tst_qgraphicseffectsource.cpp`

- **Purpose**: Verifies `QGraphicsEffectSource` behavior in Graphics View, including draw lifecycle constraints, coordinate modes, bounding rect logic, and pixmap padding semantics.
- **Important symbols/configuration**:
  - `CustomItem` (`QGraphicsRectItem`): tracks repaint count and painter used in `paint()`.
  - `CustomEffect` (`QGraphicsEffect`): tracks repaint count, source/painter pointers, margin-based `boundingRectFor`, and captures device-dependent outputs inside `draw()`.
  - `PaddingEffect` (`QGraphicsEffect`): focused harness for `source()->pixmap(coordinateMode, &offset, padMode)`.
  - Test slots:
    - Basic source metadata: `graphicsItem`, `styleOption`, `isPixmap`.
    - API/lifecycle constraints: `draw`, `update`.
    - Geometry/pixmap behavior: `boundingRect`, `clippedBoundingRect`, `deviceRect`, `pixmap`.
    - Data-driven matrix: `pixmapPadding_data` + `pixmapPadding` covering logical/device coordinates and all pad modes.
  - Expected warnings are explicitly asserted with `QTest::ignoreMessage(...)` for unsupported device-context-free calls.
- **Dependencies**:
  - Public: `QTest`, `QGraphicsEffect`, `QGraphicsView`, `QGraphicsScene`, `QGraphicsItem`, `QStyleOption`.
  - Private: `<private/qgraphicseffect_p.h>`.
  - Event/render timing helpers: `QTRY_COMPARE`, `QTRY_VERIFY`, `QCoreApplication::processEvents`, exposed window via `qWaitForWindowExposed`.
- **Integration role**:
  - Acts as regression coverage for `QGraphicsEffectSource` contracts used by Qt Widgets rendering/effect pipeline, especially around coordinate conversions and padding behavior.
- **Risks/fragility**:
  - Potential flakiness from async paint/event processing and dependence on window exposure/render loop.
  - Pixel-size/offset checks in device coordinates can be sensitive to transform or backend behavior.
  - Uses private API headers, so internal refactors can break tests.
  - A `child` item created in `clippedBoundingRect` is not explicitly removed, so later tests rely on fixture behavior staying compatible.
- **Study notes**:
  - Key invariant: some source operations (`draw`, device-coordinate `boundingRect`/`pixmap`) are valid only during `QGraphicsEffect::draw` with device context.
  - Padding expectations are precisely encoded (size, offset, corner pixel), making this file a good reference for intended `PixmapPadMode` semantics.

