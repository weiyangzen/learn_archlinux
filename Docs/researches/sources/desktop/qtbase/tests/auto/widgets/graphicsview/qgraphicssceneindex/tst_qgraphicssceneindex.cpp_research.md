# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicssceneindex/tst_qgraphicssceneindex.cpp

Source group: `group-016731-c154eb4d0eeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicssceneindex/CMakeLists.txt`

**Purpose**
Defines the `tst_qgraphicssceneindex` auto-test target for Qt Widgets/Graphics View scene indexing behavior.

**Important symbols / configuration**
- Standalone guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Feature gate:
  - `if(NOT QT_FEATURE_private_tests) return()` disables the test unless private tests are enabled.
- Test target:
  - `qt_internal_add_test(tst_qgraphicssceneindex ...)`
  - Source: `tst_qgraphicssceneindex.cpp`
  - Links private + public libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`).
- Qt private test feature flag.
- Private Qt modules, so this is not a pure public-API test.

**Integration role**
Part of QtBase’s Widgets graphics view regression coverage; ensures scene index implementations are validated in CI when private tests run.

**Risks**
- Heavy use of private libs/feature flags can make this target sensitive to internal refactors.
- Skipped entirely when `QT_FEATURE_private_tests` is off, reducing coverage in some build configs.

**Study notes**
- This file is purely wiring; actual behavioral coverage is all in `tst_qgraphicssceneindex.cpp`.
- The “linear” path in tests is exercised via `QGraphicsScene::NoIndex`, not by directly exposing internals through this CMake file.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicssceneindex/tst_qgraphicssceneindex.cpp`

**Purpose**
Regression/behavior test suite for `QGraphicsScene` indexing and item lookup semantics across BSP and linear indexing modes, including edge cases around movement, removal, and clearing.

**Important symbols / configuration**
- Test class: `tst_QGraphicsSceneIndex` with data-driven slots (`*_data` + test slots).
- Index mode parameterization:
  - `common_data()` provides `"bsp"` and `"linear"`.
  - Tests map `"linear"` → `QGraphicsScene::NoIndex`, else `QGraphicsScene::BspTreeIndex`.
- Internal index construction helper:
  - `createIndex(...)` creates `QGraphicsSceneBspTreeIndex` / `QGraphicsSceneLinearIndex` on a new `QGraphicsScene`.
  - Not used by current test slots (potential dead helper).
- Key test areas:
  - Spatial queries with scattered/overlapped items (`items(QPointF)`, `items(QRectF)`).
  - Index updates after moving items (`setPos`).
  - Signal connection invariant for `sceneRectChanged` when switching index methods.
  - Item bookkeeping transitions with untransformable flags and parent chains (`ItemIgnoresTransformations`).
  - Selection with `Qt::IntersectsItemBoundingRect` / `Qt::ContainsItemBoundingRect` using `CustomShapeItem`.
  - Removal/deletion of nested `QGraphicsWidget` subtree (`removeItems`) with view activation.
  - `scene.clear()` then add item and verify repaint (`numPaints > 0`) to ensure index regeneration.
- Meta-types:
  - `Q_DECLARE_METATYPE(Qt::ItemSelectionMode)`
  - `Q_DECLARE_METATYPE(QPainterPath)`

**Dependencies**
- Qt Test (`QTest`, `QVERIFY`, `QCOMPARE`, `QTRY_VERIFY`, `QFETCH`).
- Qt Widgets/Graphics View (`QGraphicsScene`, `QGraphicsView`, `QGraphicsItem`, `QGraphicsWidget`).
- Private headers:
  - `qgraphicsscenebsptreeindex_p.h`
  - `qgraphicssceneindex_p.h`
  - `qgraphicsscenelinearindex_p.h`
  - `qapplication_p.h`
- Event-loop/window-active behavior via `QTest::qWaitForWindowActive`, `qApp->processEvents()`.

**Integration role**
Provides low-level regression safety for scene indexing correctness and stability, especially around dynamic updates and lifecycle transitions that can cause stale index state or crashes.

**Risks**
- GUI-activation dependent tests (`qWaitForWindowActive`) may be fragile in headless/CI environments.
- Timing-based waits (`qWait(50)`) can be flaky under load.
- `createIndex()` allocates `QGraphicsScene` and index without visible cleanup and is unused; if later used in more tests, ownership/lifetime assumptions matter.
- Assertions mostly check counts/“no crash”; ordering/geometry precision regressions may slip through.

**Study notes**
- Important distinction: tests validate public behavior while relying on private internals in includes/build.
- `boundingRectPointIntersection` explicitly protects against false negatives when shape may be empty/irregular but bounding-rect modes are requested.
- `clear()` test is a direct guard against a historical class of bugs: index not rebuilt after `QGraphicsScene::clear()`.

