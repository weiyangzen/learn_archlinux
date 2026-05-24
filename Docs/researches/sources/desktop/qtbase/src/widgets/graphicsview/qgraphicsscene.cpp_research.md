# Research: sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsscene.cpp

Source group: `group-014834-fb241d08a3db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsscene.cpp`

**Purpose**
- Core implementation of `QGraphicsScene`: item ownership/lifecycle, indexing, rendering, invalidation, selection, focus/activation, and event dispatch for Graphics View.
- Bridges scene state to one or more `QGraphicsView` instances, including update batching and compatibility behavior around the `changed()` signal.

**Important symbols and configuration**
- `QGraphicsScenePrivate` is the control center for mutable state: index pointer, top-level item ordering, dirty/update queues, selection/focus/panel state, popup/modal stacks, mouse/keyboard grabbers, hover/touch/gesture tracking.
- Indexing strategy is runtime-switchable via `ItemIndexMethod`: `QGraphicsSceneBspTreeIndex` vs `QGraphicsSceneLinearIndex`.
- Deferred processing via private slots: `_q_emitUpdated`, `_q_polishItems`, `_q_processDirtyItems`, `_q_updateScenePosDescendants`.
- Render path includes recursive subtree traversal (`drawSubtreeRecursive`, `draw`) with clipping, opacity propagation, optional graphics effects, and item cache modes (`NoCache`, `ItemCoordinateCache`, `DeviceCoordinateCache`).
- Event pipeline centers on `QGraphicsScenePrivate::sendEvent()` with gesture filtering, scene event filters, descendant filters, enable-state checks, then `QGraphicsObject`/`QGraphicsItem` dispatch.
- Feature gates: `QT_CONFIG(tooltip)`, `QT_CONFIG(graphicseffect)`, `QT_NO_GESTURES`, input method handling (`QT_NO_IM` guards).

**Dependencies**
- Heavy coupling with QtWidgets internals: `QGraphicsItem(_p)`, `QGraphicsView(_p)`, `QGraphicsWidget(_p)`, scene index internals, `QApplicationPrivate`, gesture manager internals, path clipper, event internals.
- Uses QtGui painting stack (`QPainter`, `QTransform`, `QPixmapCache`, style options) and QtCore event/queued invocation mechanisms.

**Integration role**
- Acts as the hub between item tree semantics and viewport behavior:
- Scene changes are accumulated and pushed to views either directly or through `changed(QList<QRectF>)` compatibility mode.
- Maintains behavioral contracts for focus chains, modal panels, popup grabs, drag/drop routing, hover synthesis, and touch-to-item mapping.
- Provides convenience constructors/adders (`addRect`, `addText`, etc.) while preserving ownership and event/focus bookkeeping.

**Risks and sharp edges**
- Complex reentrancy and lifetime hazards: item removal can occur during event delivery, and destructor-time removal paths avoid virtual calls intentionally.
- Multiple stale-pointer mitigation paths exist (`cachedItemsUnderMouse` clearing, nulling unpolished entries), implying high fragility if modified.
- Mixed legacy/compat update behavior (`changed`-connected vs direct view updates) can cause subtle regressions.
- Rendering cache invalidation is intricate; transform changes, partial exposure, opacity, and clipping interactions are error-prone and performance-sensitive.
- Known limitations are documented in code (e.g., double-click/triple-click behavior, non-reentrant style usage comments).

**Study notes**
- Read alongside `qgraphicsscene_p.h`, `qgraphicsview.cpp`, and index implementations to understand update/index contracts.
- Trace these critical flows end-to-end: `addItem/removeItem`, `markDirty -> _q_processDirtyItems`, mouse press/grab lifecycle, and `drawSubtreeRecursive`.
- For behavior changes, validate both correctness and performance in scenes with modal panels, cached items, transformed views, and touch/gesture input.

---

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsscene.h`

**Purpose**
- Public API contract for `QGraphicsScene`: scene geometry, item queries, selection, focus, event hooks, rendering hooks, and scene-level styling/palette/font defaults.

**Important symbols and configuration**
- Core enums:
- `ItemIndexMethod { BspTreeIndex, NoIndex }`
- `SceneLayer { ItemLayer, BackgroundLayer, ForegroundLayer, AllLayers }` with `Q_DECLARE_FLAGS(SceneLayers, SceneLayer)`.
- Key properties (`Q_PROPERTY`): `backgroundBrush`, `foregroundBrush`, `itemIndexMethod`, `sceneRect`, `bspTreeDepth`, `palette`, `font`, `stickyFocus`, `minimumRenderSize`, `focusOnTouch`.
- Extension points are protected virtual handlers for input and drawing (`event`, mouse/key/drag/drop/focus/wheel/input method, `drawBackground`, `drawForeground`, `drawItems`, `focusNextPrevChild`).
- Private-slot bridge to implementation (`Q_PRIVATE_SLOT`) exposes deferred internal work without public API leakage.

**Dependencies**
- Depends on QtCore `QObject` and QtGui/QtWidgets types for geometry, painting, events, and item classes.
- Forward declarations keep compile-time coupling moderate; implementation details are encapsulated via `Q_DECLARE_PRIVATE(QGraphicsScene)` and friend classes.

**Integration role**
- Defines the stable API surface consumed by app code and by `QGraphicsView`.
- Encodes ownership and behavior expectations for adding/removing items, querying hit/collision, and scene-wide focus/activation semantics.
- Serves as subclassing seam for custom interaction and rendering policies.

**Risks and sharp edges**
- Public API is broad and stateful; incorrect overrides of event/draw handlers can break internal invariants assumed by `.cpp`.
- Friend-heavy private integration indicates tight coupling with internal classes; ABI/source compatibility constraints are significant.
- Deprecated `drawItems` remains in API, so custom code may depend on legacy painting paths.

**Study notes**
- Use this header as the contract map, then map each method to its `.cpp` path for behavior.
- Pay special attention to semantics of `sceneRect`, `itemIndexMethod`, `setSelectionArea`, `sendEvent`, and focus/activation APIs, since these drive most nontrivial scene behavior.

