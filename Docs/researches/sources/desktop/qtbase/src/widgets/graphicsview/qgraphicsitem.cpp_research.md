# Research: sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsitem.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsitem.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsitem.cpp/chunk-bee3afed1f35-00001-of-00002_research.md` |
| 2 | 262144-371110 | `Docs/researches/chunks/sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsitem.cpp/chunk-bee3afed1f35-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bee3afed1f35-00001-of-00002`

## `qgraphicsitem.cpp` (chunk `0-262144` of `2`) — Research Notes

### Purpose
Implements the core behavior of `QGraphicsItem`, the foundational node in Qt Graphics View. This chunk covers:
- High-level API/behavior docs (geometry, painting, events, stacking, focus, transforms, selection).
- Large portions of runtime implementation for parenting, visibility/enabled propagation, focus chains, transforms/mapping, caching, collision tests, and default event handlers.

### Important Symbols / Configuration
- Core class/private state:
  - `QGraphicsItem`, `QGraphicsItemPrivate`, `QGraphicsItemCache`
  - Private fields track scene/parent links, transform cache, focus chain, selection, visibility, flags, dirty state, cache mode, panel modality.
- Key enums surfaced/used heavily:
  - `GraphicsItemFlag` (`ItemIsMovable`, `ItemIsSelectable`, `ItemClipsChildrenToShape`, `ItemIgnoresTransformations`, `ItemSendsGeometryChanges`, `ItemIsPanel`, etc.)
  - `GraphicsItemChange` (pre/post change notifications via `itemChange`)
  - `CacheMode` (`NoCache`, `ItemCoordinateCache`, `DeviceCoordinateCache`)
  - `PanelModality` (`NonModal`, `PanelModal`, `SceneModal`)
- Internal helpers worth tracking:
  - `_q_adjustRect(...)` (zero-size rect normalization for collision/region ops)
  - `qt_graphicsItem_shapeFromPath(...)` (stroke-expanded shape helper)
  - Ancestor propagation: `updateAncestorFlag`, `updateAncestorFlags`
  - Transform pipeline: `combineTransformToParent`, `combineTransformFromParent`, `updateSceneTransformFromParent`, `ensureSceneTransformRecursive`
  - Scene-pos notifications: `sendScenePosChange`
  - Bounding/effects: `childrenBoundingRectHelper`, `effectiveBoundingRect`, `sceneEffectiveBoundingRect`
- Compile-time feature gates:
  - `QT_CONFIG(graphicseffect)`, `QT_CONFIG(tooltip)`, `QT_NO_CURSOR`, `QT_NO_GESTURES`

### Dependencies
- Public modules: `QtCore`, `QtGui`, `QtWidgets`.
- Tight coupling with Graphics View internals:
  - `QGraphicsScene`, `QGraphicsView`, `QGraphicsWidget`, `QGraphicsProxyWidget`
  - Private headers: `qgraphicsitem_p.h`, `qgraphicsscene_p.h`, widget/text internals, gesture manager internals.
- Cache and rendering infrastructure:
  - `QPixmapCache`, `QPainter`, `QPainterPath`, `QStyleOptionGraphicsItem`.

### Integration Role
- Acts as the contract and default behavior provider for all scene items.
- Bridges user subclass APIs (`boundingRect()`, `paint()`, event handlers) with scene/view internals (index updates, dirty marking, modality, focus dispatch, cursor/hover/touch handling).
- Maintains invariants required by `QGraphicsScene` indexing and redraw culling (notably `prepareGeometryChange()` before geometry-affecting changes).
- Coordinates parent-child propagation for visibility/enabled/flags/focus and stacking semantics.

### Risks / Fragile Areas
- Reentrancy/recursion hazards:
  - `itemChange(...)` callbacks must not call corresponding setters (`setPos`, `setVisible`, etc.) for the same change.
- Geometry/index consistency:
  - Missing `prepareGeometryChange()` before geometry-affecting updates can corrupt scene bookkeeping.
- Transform complexity:
  - Special paths for `ItemIgnoresTransformations`, ancestor flags, and view/device mapping can produce subtle coordinate bugs.
- Focus/proxy chains:
  - Focus scopes, proxy loops, and reparenting interactions are complex and easy to regress.
- Caching correctness/perf:
  - Cache invalidation paths (`update`, `scroll`, opacity/effect changes) are nuanced; stale cache or over-invalidation can occur.
- Selection/move behavior:
  - Default mouse handlers combine selection and movement logic across selected items; modifier behavior must remain consistent.

### Study Notes
- This chunk ends mid-input-method documentation; remaining behavior is in chunk 2.
- Follow-up files to correlate:
  - `qgraphicsitem.h` and `private/qgraphicsitem_p.h` for full data model/contracts.
  - `qgraphicsscene.cpp` / `qgraphicsscene_p.*` for dirty/index/event/filter/modality interactions.
  - `qgraphicsview.cpp` for paint/event delivery and cursor/hover/touch behavior.
- Good verification targets when auditing changes:
  - Reparenting + focus scope transitions
  - `ItemIgnoresTransformations` mapping paths
  - Cache mode transitions and `scroll()` behavior
  - `ItemClipsChildrenToShape` impact on collision and children bounding rects

### Chunk 2: `chunk-bee3afed1f35-00002-of-00002`

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsitem.cpp` (Chunk `00002/00002`)

### Purpose
This chunk implements the latter half of `QGraphicsItem` internals plus most concrete Graphics View item types (`Path/Rect/Ellipse/Polygon/Line/Pixmap/Text/SimpleText/ItemGroup`), along with effect-source rendering helpers and debug stream formatters. It is core behavior code for painting, geometry, hit-testing, text input, and grouping in `QtWidgets` Graphics View.

### Important symbols and configuration
- `QGraphicsItem::prepareGeometryChange()`: central geometry invalidation path; updates scene index and dirty regions.
- Index hooks: `addToIndex()`, `removeFromIndex()` guarded by ancestor clipping/containment flags.
- Input method hooks: `inputMethodQuery()`, `inputMethodHints()`, `setInputMethodHints()`, `updateMicroFocus()`.
- Selection visualization helper: `qt_graphicsItem_highlightSelected(...)`.
- Base shape class: `QAbstractGraphicsShapeItem` with cached `boundingRect`, shared `pen/brush`.
- Concrete item classes implemented here:
  - `QGraphicsPathItem`, `QGraphicsRectItem`, `QGraphicsEllipseItem`, `QGraphicsPolygonItem`, `QGraphicsLineItem`, `QGraphicsPixmapItem`.
  - `QGraphicsTextItem` with lazy `QWidgetTextControl` creation and extensive event forwarding.
  - `QGraphicsSimpleTextItem` with manual `QTextLayout` sizing/drawing.
  - `QGraphicsItemGroup` preserving scene-space transform on add/remove.
- Effect support (`QT_CONFIG(graphicseffect)`): `QGraphicsItemEffectSourcePrivate::{boundingRect, draw, pixmap, paddedEffectRect}`.
- Debug operators (`QT_NO_DEBUG_STREAM`): pretty-print item/object/change/flag values.
- Feature gates/macros used:
  - `QT_NO_GESTURES`
  - `QT_NO_TEXTHTMLPARSER`
  - `QT_NO_IMAGE_HEURISTIC_MASK`
  - `QT_CONFIG(graphicseffect)`
  - `QT_NO_DEBUG_STREAM`

### Dependencies
- Scene internals: `QGraphicsScenePrivate`, scene index (`index->prepareBoundingRectChange/addItem/removeItem`), dirty marking.
- Painting/layout: `QPainter`, `QPainterPath`, `QTextLayout`, `QTextDocumentLayout`, `QStackTextEngine`.
- Input/IME/focus: `QApplication`, `QGuiApplication::inputMethod()`, `QInputMethodEvent`, focus widget handling.
- Text control engine: `QWidgetTextControl` (signals for update/document size/visibility/link events).
- Transform stack: `QTransform`, `QMatrix4x4`, `QGraphicsTransform`.
- Pixmap masking/path generation: `QPixmap`, `QBitmap`, `QRegion`, `qt_regionToPath`.

### Integration role
- This code is the concrete implementation layer that the Graphics View framework relies on for:
  - geometry correctness and scene indexing,
  - per-item shape/bounding behavior for redraw and hit testing,
  - event routing for interactive text editing,
  - item grouping semantics preserving scene-space appearance,
  - optional graphics effects source capture and rendering,
  - diagnostic logging for item state/change flags.

### Risks and gotchas
- Missing `prepareGeometryChange()` before shape/rect/line/path mutation will desync scene index and invalidation.
- Cached bounds/shapes (`boundingRect`, `hasShape`) must be invalidated exactly on relevant mutations.
- `QGraphicsItemGroup::{addToGroup,removeFromGroup}` is explicitly expensive (multiple transform decompositions/inversions).
- `QGraphicsPixmapItem::MaskShape`/heuristic masks can be costly in memory/CPU compared to bounding-rect mode.
- `QGraphicsTextItem` has complex event/focus/IME coupling; regressions here often show up as cursor, focus-chain, or virtual keyboard issues.
- Several “extension” virtual hooks intentionally no-op; consumers should not assume behavior unless subclass overrides.

### Study notes
- Cross-check this chunk with earlier definitions in chunk `00001/00002` for shared helpers (for example `qt_graphicsItem_shapeFromPath`) and base `QGraphicsItem` event/transform logic.
- For behavior debugging, trace: mutator (`setXxx`) -> `prepareGeometryChange()` -> scene dirty/index calls -> `boundingRect()/shape()/paint()`.
- For text issues, focus on `QGraphicsTextItemPrivate::textControl()` lazy init and `sceneEvent()` IME update/reset logic.
