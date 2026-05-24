# Research: sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsgridlayoutengine.cpp

Source group: `group-014832-b568a301391c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraph_p.h`
- **Purpose:** Internal generic graph utility (`Graph<Vertex, EdgeData>`) used by Graphics View layout solvers.
- **Key symbols/config:** `Graph`, nested `const_iterator`, `createEdge/removeEdge/takeEdge`, `connections()`, `vertices()`, `serializeToDot()` (debug). Guarded by `QT_REQUIRE_CONFIG(graphicsview)`.
- **Dependencies:** `QHash`, `QSet`, `QList`, `std::less`, Qt debug macros.
- **Integration role:** Stores bidirectional edges for anchor graphs; used by `QGraphicsAnchorLayoutPrivate` for constraint graph traversal/simplification.
- **Risks:** Raw pointer ownership is manual (`removeEdge` deletes `EdgeData*`), so misuse can leak/double-delete. `removeDirectedEdge` asserts edge existence. Template is not fully generic in debug path (`Vertex::toString()`, `EdgeData` fields expected).
- **Study notes:** Edge is represented twice (both directions) but shares one `EdgeData*`; `connections()` deduplicates via pointer ordering.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsanchorlayout.cpp`
- **Purpose:** Public API implementation for `QGraphicsAnchor` and `QGraphicsAnchorLayout`.
- **Key symbols/config:** `addAnchor`, `addAnchors`, `addCornerAnchors`, spacing setters/getters, `setGeometry`, `sizeHint`, `removeAt`, `invalidate`.
- **Dependencies:** Private implementation (`qgraphicsanchorlayout_p.h`), `QGraphicsLayout` lifecycle, Qt anchor enums.
- **Integration role:** Thin façade over private graph/solver engine; invalidates layout after structural/property changes.
- **Risks:** API docs mention undefined behavior if anchoring ancestors of layout; heavy reliance on private state consistency in destructor cleanup.
- **Study notes:** `sizeHint()` forces one-time graph calculation after invalidation; geometry update computes both orientation vertex positions before setting item geometries.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsanchorlayout.h`
- **Purpose:** Public declarations for anchor-based layout classes.
- **Key symbols/config:** `QGraphicsAnchor` (`spacing`, `sizePolicy` properties), `QGraphicsAnchorLayout` layout API.
- **Dependencies:** `QGraphicsLayout`, `QGraphicsLayoutItem`, `QSizePolicy`, Qt anchor/corner/orientation enums.
- **Integration role:** Public contract for anchor graph layout; private classes are friends.
- **Risks:** Public API stability expected, but behavior depends on private solver limitations documented elsewhere.
- **Study notes:** `QGraphicsAnchor` constructor is private; instances are created/managed by layout internals.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsanchorlayout_p.cpp`
- **Purpose:** Core internal engine for anchor layout graph building, simplification, LP solving, and geometry interpolation.
- **Key symbols/config:** `g_offset`, `AnchorData::refreshSizeHints`, `ParallelAnchorData`/`SequentialAnchorData`, `simplifyGraph*`, `calculateGraphs*`, `solveMinMax`, `solvePreferred`, `setItemsGeometries`, `hasConflicts`.
- **Dependencies:** `Graph` utility, `QSimplex` (`qsimplex_p.h`), `QLayoutStyleInfo`, item size policies/hints, style spacing APIs.
- **Integration role:** Converts anchors into constraints, partitions trunk/non-trunk, solves min/pref/max, then propagates/interpolates sizes for runtime geometry updates.
- **Risks:** High algorithmic complexity; many raw-pointer allocations and restoration paths. Feasibility failures trigger fallback/flags. Several comments mark edge cases/assumptions (cycles, center anchors, vertex simplification order).
- **Study notes:** Key pipeline is `refresh hints -> simplify -> find paths -> constraints -> solve -> propagate -> restore`. Float-item detection affects conflict reporting and geometry fallback behavior.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsanchorlayout_p.h`
- **Purpose:** Private data model and internal APIs for anchor layout.
- **Key symbols/config:** `AnchorVertex`, `AnchorData` (Normal/Sequential/Parallel; dependency flags), `GraphPath`, `QGraphicsAnchorPrivate`, `QGraphicsAnchorLayoutPrivate`.
- **Dependencies:** Internal Qt private headers (`qgraphicslayout_p.h`, `qgridlayoutengine_p.h`, `qsimplex_p.h`), `qgraph_p.h`.
- **Integration role:** Defines all graph nodes/edges, solver state, simplification bookkeeping, and cached style/interpolation data.
- **Risks:** Non-API private header; bitfields and pointer ownership are delicate. `using namespace QtGraphicsAnchorLayout` in header broadens namespace exposure internally.
- **Study notes:** `QHVContainer` stores horizontal/vertical paired state; center-anchor constraints are modeled explicitly as simplex constraints.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsgridlayout.cpp`
- **Purpose:** Public `QGraphicsGridLayout` behavior implemented on top of `QGraphicsGridLayoutEngine`.
- **Key symbols/config:** `addItem`, spacing/row/column policies, stretch factors, alignment setters, `setGeometry`, `sizeHint`, `removeAt/removeItem`.
- **Dependencies:** `QGraphicsGridLayoutEngine`, `QGraphicsLayoutStyleInfo`, `QGraphicsLayout` base.
- **Integration role:** API wrapper handling validation, ownership semantics, invalidation, and margin/RTL adjustment before delegating to engine.
- **Risks:** Manual ownership transfer rules can be misused by callers; index/row/column validation is runtime warning-based.
- **Study notes:** Removal recalculates trailing row/column counts when deleting bottom/rightmost occupants.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsgridlayout.h`
- **Purpose:** Public API declaration for graphics-view grid layout.
- **Key symbols/config:** Comprehensive row/column spacing, size hints, stretch, alignment, and item management functions.
- **Dependencies:** `QGraphicsLayout`, `QGraphicsLayoutItem`, Qt alignment/types.
- **Integration role:** Stable interface mirroring QWidget grid-layout capabilities for Graphics View items.
- **Risks:** Behavior details (style spacing, dynamic constraints) are engine-driven and not visible here.
- **Study notes:** Inline convenience `addItem(item,row,column,alignment)` maps to span `(1,1)`.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsgridlayoutengine.cpp`
- **Purpose:** Graphics-specific adapter logic for generic grid layout engine items.
- **Key symbols/config:** `QGraphicsGridLayoutEngineItem::hasDynamicConstraint`, `dynamicConstraintOrientation`, `isEmpty`; engine alignment/stretch item-level setters/getters.
- **Dependencies:** `QGraphicsLayoutItemPrivate` for HFW/WFH checks, `QGridLayoutEngine` base.
- **Integration role:** Bridges `QGraphicsLayoutItem` capabilities into `QGridLayoutEngine` abstractions.
- **Risks:** Dynamic constraint orientation assumes one dominant mode (`hasHeightForWidth` checked first).
- **Study notes:** Item emptiness directly defers to `QGraphicsLayoutItem::isEmpty()` to suppress geometry participation.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsgridlayoutengine_p.h`
- **Purpose:** Private declarations for graphics grid engine/item adapter.
- **Key symbols/config:** `QGraphicsGridLayoutEngineItem` overrides (`sizePolicy`, `controlTypes`, `sizeHint`, `setGeometry`, dynamic constraint hooks), `QGraphicsGridLayoutEngine` helper lookups and APIs.
- **Dependencies:** `qgridlayoutengine_p.h`, `QGraphicsLayoutItem`, `QSizePolicy`.
- **Integration role:** Type bridge between graphics layout items and generic row/column solver engine.
- **Risks:** Linear scan `indexOf` may be hot in large layouts; private API subject to change.
- **Study notes:** `findLayoutItem`/`indexOf` are central for item-targeted operations (alignment/stretch).

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsitem.h`
- **Purpose:** Core public Graphics View item API: scene graph node, painting, events, transform, input, selection, hierarchy.
- **Key symbols/config:** `QGraphicsItem` flags/change enums, cache modes, modality, mapping APIs, event virtuals, custom data; `QGraphicsObject`; many concrete item subclasses; `qgraphicsitem_cast`.
- **Dependencies:** QtCore/QtGui types, scene/event classes, paint system, transform stack.
- **Integration role:** Foundation type used by all graphics-view layouts/items (including anchor/grid layout items and widgets).
- **Risks:** Very broad API surface with complex interaction semantics (flags, opacity propagation, event routing, transforms).
- **Study notes:** Strong split between lightweight `QGraphicsItem` and QObject-enabled `QGraphicsObject`; type-safe casting uses `type()` IDs.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsitem_p.h`
- **Purpose:** Internal state and helper machinery backing `QGraphicsItem`.
- **Key symbols/config:** `QGraphicsItemPrivate`, packed bitfields, transform/cache/effect bookkeeping, child ordering (`qt_closestLeaf`), dirty propagation, focus handling.
- **Dependencies:** `qgraphicsview_p.h`, transform privates, pixmap cache, optional graphics effects.
- **Integration role:** Performance-critical implementation layer for scene updates, stacking, invalidation, and rendering cache behavior.
- **Risks:** Highly stateful mutable internals; bitfield correctness and dirty-flag transitions are fragile.
- **Study notes:** `ensureSortedChildren`, `markParentDirty`, and scene-transform invalidation are key to update correctness/perf.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsitemanimation.cpp`
- **Purpose:** Deprecated simple keyframe interpolation helper for `QGraphicsItem`.
- **Key symbols/config:** `QGraphicsItemAnimationPrivate`, per-channel keyframe lists (`Pair`), `linearValueForStep`, `setStep`, `transformAt`, timeline hookup.
- **Dependencies:** `QGraphicsItem`, `QTimeLine`, `QTransform`, `QPointer`.
- **Integration role:** Legacy animation utility applying interpolated pos/transform each timeline step.
- **Risks:** Deprecated API; `setTimeLine` deletes previous timeline pointer (ownership surprise potential). Only linear interpolation; no easing/advanced blending.
- **Study notes:** Step domain strictly `[0,1]` with runtime warnings; key insertions replace existing step values via sorted lower_bound.

## `sources/desktop/qtbase/src/widgets/graphicsview/qgraphicsitemanimation.h`
- **Purpose:** Public declaration of deprecated `QGraphicsItemAnimation`.
- **Key symbols/config:** Scheduling APIs for pos/rotation/translation/scale/shear, list query APIs, `setStep` slot, hooks `beforeAnimationStep/afterAnimationStep`.
- **Dependencies:** `QObject`, `QGraphicsItem`, `QTimeLine`, `QTransform`.
- **Integration role:** Header-level legacy interface for timeline-driven item transform animation.
- **Risks:** Deprecated status implies maintenance/migration risk.
- **Study notes:** Designed for subclass extensibility through step hooks; state is entirely managed in private class.

