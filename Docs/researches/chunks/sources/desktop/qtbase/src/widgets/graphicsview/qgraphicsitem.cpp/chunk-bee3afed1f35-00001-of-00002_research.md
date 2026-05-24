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
