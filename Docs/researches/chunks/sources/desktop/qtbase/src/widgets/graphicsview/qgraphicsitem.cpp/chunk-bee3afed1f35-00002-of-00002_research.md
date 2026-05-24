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
