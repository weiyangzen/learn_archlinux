# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsitem/tst_qgraphicsitem.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsitem/tst_qgraphicsitem.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsitem/tst_qgraphicsitem.cpp/chunk-924271ff86b2-00001-of-00002_research.md` |
| 2 | 262144-452679 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsitem/tst_qgraphicsitem.cpp/chunk-924271ff86b2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-924271ff86b2-00001-of-00002`

### `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsitem/tst_qgraphicsitem.cpp` (chunk 1/2)

**Purpose**
- Large Qt Widgets auto-test suite for `QGraphicsItem` behavior in the Graphics View framework.
- Verifies core contracts: construction defaults, parenting/scene membership, event delivery, selection/focus, geometry mapping, transforms, clipping, opacity, stacking, and many historical bug regressions (`QTBUG_*`, `task*` cases).

**Important symbols and configuration**
- Platform/test macros:
  - `Q_CHECK_PAINTEVENTS` (Windows desktop-availability guard).
  - `COMPARE_REGIONS` differs on macOS vs others (full-update behavior on Cocoa).
- Event injection helpers:
  - `sendMousePress/Move/Release/Click`, `sendKeyPress/Release/Click`.
- Test instrumentation classes:
  - `EventSpy`, `EventSpy2` (event filter counters).
  - `EventTester`, `MyGraphicsView` (repaint/exposed-region tracking).
  - `ItemChangeTester` (captures `QGraphicsItem::itemChange` transitions and old/new values).
  - Many targeted helper items (`HoverItem`, `ChildEventTester`, `HarakiriItem`, etc.) used to assert specific semantics.
- Heavy use of `QTest` features:
  - data-driven tests (`*_data()`), `QTRY_COMPARE/QTRY_VERIFY`, `QSignalSpy`, synthetic events through `QCoreApplication::sendEvent`.

**Dependencies**
- Public Qt modules: `QtTest`, `QtWidgets`, `QtGui` (`QGraphicsScene/View/Item`, events, painter primitives, effects, widgets).
- Private Qt headers: `qgraphicsitem_p.h`, `qgraphicsview_p.h`, `qgraphicsscene_p.h`, `qinputdevice_p.h`, `qeventpoint_p.h`, `qapplication_p.h`.
- Reliance on platform capability checks (`QPlatformIntegration::WindowActivation`) and actual window exposure/activation in many tests.

**Integration role**
- Acts as a broad regression net for `QGraphicsItem` internals and public API semantics inside QtBase CI.
- Encodes expected cross-feature interactions (e.g., flags + focus + selection + scene transitions) that protect against subtle behavior regressions when changing Graphics View internals.

**Risks / fragility points**
- Flakiness risk from UI timing/exposure/focus dependencies (`qWaitForWindowExposed`, activation requirements, timer-driven tests).
- Platform divergence handled by macros/skips; behavior differences can still mask regressions.
- Precision-sensitive assertions (`qreal`/float rounding; explicit skips when `sizeof(qreal) != sizeof(double)`).
- Private-header coupling means internal refactors can break tests even when public behavior is unchanged.
- File is monolithic and stateful (many custom helpers/global counters), making failures harder to localize.

**Study notes**
- Chunk covers scaffolding plus broad foundational behavior tests; it ends mid-function (`itemStacksBehindParent`), so stacking/late-suite logic continues in chunk 2.
- Useful mental grouping while reading:
  - lifecycle/ownership (`construction`, `destruction`, `scene`, parent/child),
  - interaction state (`visible/enabled/selected/focus/hover/mouse`),
  - geometry/transforms (`map*`, `sceneTransform`, bounding rect variants),
  - rendering/clip/opacity (`shape`, clipping flags, repaint region checks),
  - callback contract validation (`itemChange`, event filters).

### Chunk 2: `chunk-924271ff86b2-00002-of-00002`

## `tst_qgraphicsitem.cpp` (chunk 2/2) — Research Notes

### Purpose
This chunk is the back half of a large Qt Widgets autotest file focused on `QGraphicsItem`/`QGraphicsScene` behavior. It validates rendering order, clipping/transforms, caching/update invalidation, focus/panel activation/modality, touch/mouse/key event routing, and many historical regressions (`QTBUG_*`, `QT_*` cases).

### Important symbols and configuration
- Test harness patterns:
  - `QTRY_COMPARE`, `QTRY_VERIFY`, `QCOMPARE`, `QVERIFY`, data-driven `*_data()` rows.
  - Heavy use of `qWaitForWindowExposed`, `qWaitForWindowActive`, `processEvents()` for async GUI state.
- Helper test classes in this chunk:
  - `ClippingAndTransformsScene`, `TransformDebugItem`, `Track`, `MyStyleOptionTester`
  - `MoveWhileDying`, `MyRectItem`, `FocusScopeItem` + `FocusScopeItemPrivate`
  - `TouchEventTestee`, `MyGraphicsItemWithItemChange`, `MyGraphicsWidget`, `MyWidgetWindow`
- Utility macros/helpers:
  - `QCOMPARE_TRANSFORM`, `COMPARE_POINTF`, `COMPARE_SIZEF`
  - touch-point construction helpers (`createTouchPoints`, fuzzy compare helpers)
- Key flags/properties exercised:
  - `ItemClipsChildrenToShape`, `ItemIgnoresTransformations`
  - `ItemUsesExtendedStyleOption`, `ItemSendsGeometryChanges`, `ItemSendsScenePositionChanges`
  - `ItemIsPanel`, `ItemIsFocusScope`, `ItemStopsClickFocusPropagation`, `ItemStopsFocusHandling`
  - cache modes: `NoCache`, `ItemCoordinateCache`, `DeviceCoordinateCache`
  - modality: `NonModal`, `PanelModal`, `SceneModal`

### Dependencies
- Public Qt modules: Graphics View classes (`QGraphicsItem`, `QGraphicsScene`, `QGraphicsView`, effects, widgets/text/proxy items), Qt Test, painting/image APIs.
- Private/internal APIs visible in tests:
  - `QGuiApplicationPrivate::platformIntegration()`
  - `QGraphicsViewPrivate` / `qt_widget_private`
  - `QGraphicsItemPrivate`/`QGraphicsItemCache`
  - `QInputDevicePrivate`, `QMutableTouchEvent`, `QMutableEventPoint`
  - `QApplicationPrivate::setActiveWindow`
- These private dependencies indicate white-box coverage tied to Qt internals.

### Integration role
- Acts as a regression firewall for Graphics View internals:
  - stacking/sorting and hit testing with transforms/effects
  - cache lifecycle correctness under move/rotate/scale/show/hide
  - focus proxy/subfocus/focus-scope semantics in nested trees/panels
  - panel activation and modality interactions (mouse/hover/key/grab/focus)
  - touch coordinate mapping through view transforms and `ItemIgnoresTransformations`
- Ends with `QTEST_MAIN(tst_QGraphicsItem)`, confirming this is the executable entry for the test suite.

### Risks and fragility points
- Timing/event-loop sensitivity (`qWait`, `processEvents`) may be flaky on slow/CI platforms.
- Platform capability branching (`WindowActivation`) can hide failures on some backends.
- Pixel and painted-region assertions are strict and sensitive to rendering/back-end changes.
- Reliance on private APIs means internal refactors can break tests even if public behavior is unchanged.
- Very broad monolithic file increases maintenance cost and makes failures harder to isolate quickly.

### Study notes
- Best read by theme, not linearly:
  1. Caching/update invalidation (`cacheMode*`, `update*`, `scroll`, device cache rotations)
  2. Focus/panel/modality (`focusProxy`, `focusScope*`, `panel*`, `modality_*`)
  3. Transform/hit-testing (`deviceTransform*`, untransformable cases, scene transform cache)
  4. Regression-specific tests (`QTBUG_*`, `QT_*`) to learn historical edge cases.
- This chunk is a **partial view continuation** (starts mid-test context, then defines many standalone test cases through file end).
