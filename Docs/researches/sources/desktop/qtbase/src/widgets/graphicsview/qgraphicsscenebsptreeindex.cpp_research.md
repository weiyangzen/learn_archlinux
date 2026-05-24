# Research: sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsscenebsptreeindex.cpp

Source group: `group-014835-22f997e9e424`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsscene_bsp.cpp`
- **Purpose:** Implements `QGraphicsSceneBspTree` spatial partitioning (binary space partition tree) for fast candidate-item lookup by rect.
- **Important symbols/config:** `initialize(rect, depth)`, recursive `initialize(..., index)`, `climbTree(visitor, rect)`, `insertItem/removeItem/removeItems`, `items(rect, onlyTopLevelItems)`, `rectForIndex()`, `leafCnt`.
- **Dependencies:** `qgraphicsscene_bsp_p.h`, private `qgraphicsitem_p.h` (uses `d_ptr`, `itemDiscovered`, visibility, parent/top-level resolution).
- **Integration role:** Core low-level container used by BSP scene index to store and query likely-hit items before exact geometric filtering.
- **Risks:** Tree memory grows exponentially with depth; recursive traversal/initialization; `items()` mutates `itemDiscovered` flags for dedup (stateful, non-thread-safe assumption); leaf list ops (`prepend`, `removeAll`) are linear.
- **Study notes:** Split axis alternates horizontal/vertical by level; query rectangle can traverse both children when crossing split; `rectForIndex()` reconstructs sub-rect via parent split and odd/even child index.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsscene_bsp_p.h`
- **Purpose:** Private declaration of `QGraphicsSceneBspTree`.
- **Important symbols/config:** `Node { Type {Horizontal, Vertical, Leaf}, union { offset / leafIndex } }`; arrays `nodes`, `leaves`; index helpers `firstChildIndex`, `parentIndex`.
- **Dependencies:** Qt containers/types (`QList`, `QRectF`, `QSet`), forward-declared `QGraphicsItem`.
- **Integration role:** Internal API consumed by BSP index implementation, not public Qt API.
- **Risks:** Union correctness depends on `Node::type`; private header may change across Qt versions.
- **Study notes:** Tree uses array-based binary heap indexing rather than pointer-linked nodes.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsscene_p.h`
- **Purpose:** Large private state/behavior for `QGraphicsScene` internals (item lifecycle, painting, input routing, focus/grab, dirty propagation, sorting, gestures/touch).
- **Important symbols/config:** `QGraphicsScenePrivate`, `indexMethod/index`, top-level item sorting flags, dirty-item pipeline (`markDirty`, `_q_processDirtyItems`, `resetDirtyItem`), event dispatch/filtering, modal/popup/focus/mouse/keyboard grab stacks.
- **Dependencies:** `qgraphicsitem_p.h`, `qgraphicsview_p.h`, QObject private internals, many Qt GUI/Widgets classes.
- **Integration role:** Central orchestrator that calls scene index for discovery and coordinates rendering/event delivery with item/private state.
- **Risks:** High state complexity (many bitfields and caches); subtle ordering/reentrancy bugs possible around dirty processing, focus/grab transitions, and deferred updates.
- **Study notes:** `_q_adjustRect()` expands zero width/height rects slightly to avoid false negatives from `QRectF::intersects()` edge behavior.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsscenebsptreeindex.cpp`
- **Purpose:** Concrete `QGraphicsSceneIndex` using BSP tree for scalable item discovery.
- **Important symbols/config:** `QGraphicsSceneBspTreeIndexPrivate` fields (`bspTreeDepth`, `indexTimer`, `indexedItems/unindexedItems/untransformableItems`, `removedItems`, sort-cache flags); `_q_updateIndex()`, `purgeRemovedItems()`, `resetIndex()`, `estimateItems()`, `sortItems()`, `itemChange()`.
- **Dependencies:** `qgraphicsscene_bsp_p.h`, `qgraphicssceneindex_p.h`, `qgraphicsscene_p.h`, item private flags and stacking comparators.
- **Integration role:** Default high-performance index option for `QGraphicsScene`; batches indexing via timer and handles dynamic updates/scene-rect resets.
- **Risks:** Deferred indexing means temporary staleness; frequent item churn can trigger rebuilds; removed-item purge during destruction is delicate; sort cache invalidation correctness is critical for Z-order results.
- **Study notes:** Auto-depth heuristic uses `intmaxlog(itemCount)` with floor minimum around 5 and rebuild slack threshold; items ignoring transforms or under clipping ancestors bypass BSP into separate list.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsscenebsptreeindex_p.h`
- **Purpose:** Private declaration for BSP index public/private classes and internals.
- **Important symbols/config:** `QGraphicsSceneBspTreeIndex` (Q_PROPERTY `bspTreeDepth`), private slots `_q_updateSortCache/_q_updateIndex`, timer default `QGRAPHICSSCENE_INDEXTIMER_TIMEOUT=2000`, private storage lists and cache flags.
- **Dependencies:** `qgraphicssceneindex_p.h`, `qgraphicsitem_p.h`, `qgraphicsscene_bsp_p.h`, Qt timer/container types.
- **Integration role:** Defines extension points used by scene/index friendship and Qt meta-object queued updates.
- **Risks:** Inline `QRectF_intersects` is custom geometry logic; any divergence from Qt rect semantics can cause subtle hit-test inconsistencies.
- **Study notes:** Sorting comparators can use cached `globalStackingOrder` to avoid repeated structural comparisons.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicssceneevent.cpp`
- **Purpose:** Implements graphics-scene event classes and payload storage for mouse/wheel/context/hover/help/dragdrop/resize/move.
- **Important symbols/config:** Base `QGraphicsSceneEventPrivate` (`widget`, `timestamp`); per-event private structs with coordinate/button/modifier fields; getters/setters; debug stream operator for diagnostics.
- **Dependencies:** `qgraphicssceneevent.h`, Qt event/core/gui types, `qgraphicsview.h`, `qgraphicsitem.h`, debug helpers.
- **Integration role:** Translation boundary object model between `QGraphicsView` native events and `QGraphicsScene`/`QGraphicsItem` handlers.
- **Risks:** Raw pointers (`widget`, drag-drop `source`, `mimeData`) are non-owning and lifetime-sensitive; many mutable setters are internal and correctness depends on caller setup.
- **Study notes:** Carries multiple coordinate spaces (item/scene/screen) plus “last” coordinates; supports modern wheel metadata (`phase`, `pixelDelta`, `inverted`) and mouse synthesis source/flags.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicssceneevent.h`
- **Purpose:** Public API declarations for all `QGraphicsScene*Event` types.
- **Important symbols/config:** Event classes expose rich position/state accessors; copy disabled; timestamp API on base event; drag-drop action negotiation APIs.
- **Dependencies:** QtCore event/geometry containers, QtGui types, forward declarations for widget/mime.
- **Integration role:** Stable interface consumed by item and scene subclasses handling graphics-view events.
- **Risks:** API breadth requires consistent producer behavior in `QGraphicsView`; misuse of setters is mostly internal but can affect custom event synthesis.
- **Study notes:** Design mirrors corresponding QWidget/QEvent families while adding scene/item coordinate context.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicssceneindex.cpp`
- **Purpose:** Abstract scene-index base behavior plus default refinement pipeline from coarse estimates to exact matches.
- **Important symbols/config:** Intersectors (`intersect_rect`, `intersect_point`, `intersect_path`), `itemCollidesWithPath`, recursive traversal `recursive_items_helper`, overloads of `items(...)`, default `estimateTopLevelItems`.
- **Dependencies:** `qgraphicssceneindex_p.h`, scene/item private data, `QPainterPath`, transforms.
- **Integration role:** Shared logic for all concrete indices (BSP, linear, custom) to produce correct selection/hit-test semantics.
- **Risks:** Transform inversion/mapping is math-heavy and performance-sensitive; deep item trees rely on recursion; clipping/opacity/child-order correctness is subtle.
- **Study notes:** For untransformable items, tests map query geometry through device transform path; helper adjusts zero-size rects to avoid intersection false negatives.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicssceneindex_p.h`
- **Purpose:** Private declarations for `QGraphicsSceneIndex` and helper machinery.
- **Important symbols/config:** `QGraphicsSceneIndexIntersector` function pointer type; `QGraphicsSceneIndexPrivate::items_helper()` inline orchestration; friendship with scene/item internals.
- **Dependencies:** `qgraphicsscene_p.h`, QObject private API, transforms/Qt namespace enums.
- **Integration role:** Internal scaffolding connecting top-level estimate results to recursive exact filtering.
- **Risks:** Private coupling to scene/item internals can break across versions; ordering behavior depends on ascending traversal then manual reverse for descending.
- **Study notes:** `items_helper()` always starts from estimated top-level items in ascending order, then flips final list if needed.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsscenelinearindex.cpp`
- **Purpose:** Translation unit for linear index class documentation and MOC inclusion; logic is mostly inline in header.
- **Important symbols/config:** No substantive runtime logic here beyond generated meta-object linkage.
- **Dependencies:** `qgraphicsscenelinearindex_p.h`.
- **Integration role:** Keeps linear index type available as simple alternative to BSP index.
- **Risks:** None specific in this file; behavior/risk lives in header implementation.
- **Study notes:** Useful as minimal baseline index for small scenes or deterministic debugging.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsscenelinearindex_p.h`
- **Purpose:** Private inline implementation of simple linear scene index.
- **Important symbols/config:** Stores all items in `m_items`; `estimateItems()` ignores rect and returns all; `removeItem()` keeps sorted prefix via `m_numSortedElements`, then `lower_bound` erase.
- **Dependencies:** `qgraphicssceneindex_p.h`, `QGraphicsItem`, STL sort/merge/lower_bound.
- **Integration role:** Low-complexity index strategy; no spatial partitioning.
- **Risks:** Query complexity is linear; `items(order)` ignores order parameter; remove path relies on pointer-order sorting mechanics and can incur sort/merge cost.
- **Study notes:** Good contrast point to BSP index when studying tradeoff: cheap maintenance vs expensive query filtering.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicstransform.cpp`
- **Purpose:** Implements transform framework (`QGraphicsTransform`) and concrete `QGraphicsScale` / `QGraphicsRotation`.
- **Important symbols/config:** `QGraphicsTransformPrivate::setItem/updateItem`; `QGraphicsTransform::update()`; scale properties (`origin`, `x/y/zScale`) and `applyTo`; rotation properties (`origin`, `angle`, `axis`) and `applyTo` with `projectedRotate`.
- **Dependencies:** `qgraphicsitem_p.h`, transform privates, `QMatrix4x4`, numeric helpers.
- **Integration role:** Per-item transform chain components used by `QGraphicsItem` for animatable, property-driven transformations.
- **Risks:** Frequent property changes call `prepareGeometryChange()` and mark scene transform dirty (potentially expensive); rotation semantics for non-Z axes involve 3D projection and can surprise users.
- **Study notes:** `QGraphicsRotation::setAngle(NaN)` becomes a no-op at apply time; axis convenience method maps `Qt::Axis` to unit vectors.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicstransform.h`
- **Purpose:** Public API for abstract graphics transform and built-in scale/rotation subclasses.
- **Important symbols/config:** Pure virtual `applyTo(QMatrix4x4*)`; Q_PROPERTY definitions for animation-friendly properties; change signals (`originChanged`, `scaleChanged`, `angleChanged`, `axisChanged`).
- **Dependencies:** QObject, `QVector3D`, `QTransform`, `QMatrix4x4`.
- **Integration role:** User-facing extension point for custom transform objects attached to `QGraphicsItem`.
- **Risks:** Subclass authors must call `update()` on state changes; failure leads to stale item transforms.
- **Study notes:** Supports composition of multiple transform objects in ordered sequence.

## FILE: `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicstransform_p.h`
- **Purpose:** Private backing for `QGraphicsTransform`.
- **Important symbols/config:** `QGraphicsTransformPrivate` with owning-item pointer, `setItem()`, static `updateItem()`.
- **Dependencies:** QObject private API; forward-declared `QGraphicsItem`.
- **Integration role:** Bridges transform object lifecycle with item transform-data bookkeeping.
- **Risks:** Internal-only contract; misuse can desync item transform list and dirty flags.
- **Study notes:** Central invariant is “transform attached to at most one item at a time,” enforced in `setItem()`.

