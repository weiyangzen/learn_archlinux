# Research: sources/desktop/qtbase/src/gui/painting/qpaintengineex.cpp

Source group: `group-014373-a96b757c63c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/painting/qpaintengineex.cpp`

**Purpose**
- Implements the shared behavior of `QPaintEngineEx` and some `QVectorPath` helpers: path bounds/caching, stroke generation, shape convenience drawing, clip replay, and text/glyph path fallback.
- Acts as the “default geometry pipeline” that converts high-level painter primitives into `QVectorPath` + `fill()`/`clip()` calls for backend engines.

**Important symbols / configuration**
- `QVectorPath::~QVectorPath()`, `controlPointRect()`, `addCacheData()`: manages per-engine cached path data and cached control-point bounds.
- `QPaintEngineExPrivate::replayClipOperations()` / `hasClipOperations()`: replays `QPainter` clip stack (`QPainterClipInfo`) into engine clip calls.
- Static element-type tables (`qpaintengineex_*_types`) for fast construction of lines/rects/ellipses/rounded-rect paths without per-call allocations.
- Stroke hooks (`qpaintengineex_moveTo/lineTo/cubicTo`) + `StrokeHandler`: collect stroker output into raw point/type buffers.
- `QPaintEngineEx::stroke(...)`: core stroke algorithm, including dash simplification for huge invisible dash counts and separate cosmetic vs non-cosmetic transform handling.
- `QT_DEBUG_DRAW` and `QT_NO_DEBUG_STREAM` gates debug output paths.

**Dependencies**
- Internal/private Qt painting stack: `qpainter_p.h`, `qstroker_p.h`, `qvectorpath_p.h`, `qpainterpath_p.h`, `qfontengine_p.h`, `qstatictext_p.h`.
- Uses `QStroker`, `QDashStroker`, `QPainterState`, `QFontEngine`, `QTransform`, `QRegion`, `QPainterPath`, `QStaticTextItem`.

**Integration role**
- Provides default implementations for many `QPaintEngine` virtuals (`drawRects`, `drawLines`, `drawPolygon`, `drawEllipse`, `drawPath`, `drawPoints`, `drawTiledPixmap`, etc.) so concrete engines mainly implement core primitives (`fill`, `clip`, image/pixmap draws, state-change notifications).
- Bridges text rendering to path fill (`drawStaticTextItem`) when glyph caching/direct glyph rendering is not chosen.
- Ensures clip/state replay correctness when engines need to rebuild clip state.

**Risks / edge cases**
- Heavy reliance on mutable engine state (`state()->matrix`, opacity/hints) with temporary overrides; missing restore would break subsequent draws (code restores explicitly, but this is fragile).
- Dash fallback heuristic (`extent/patternLength > repetitionLimit`) intentionally degrades fidelity to avoid pathological workload.
- Several chunked loops use fixed decrement/advance patterns (e.g., line batches) that are correct but non-obvious and easy to regress during refactors.
- `QVectorPath` cache cleanup depends on correct `cleanup` callback ownership semantics from callers.

**Study notes**
- Read `stroke()` first; it explains most geometry/state conventions of `QPaintEngineEx`.
- Track cosmetic-pen path: it pretransforms geometry then temporarily resets painter matrix for fill.
- `qt_painterPathFromVectorPath()` is useful for understanding vector-path encoding and element/type alignment assumptions.

---

## FILE: `sources/desktop/qtbase/src/gui/painting/qpaintengineex_p.h`

**Purpose**
- Private header defining the `QPaintEngineEx` abstraction and its private data (`QPaintEngineExPrivate`) used by Qt’s extended paint engines.

**Important symbols / configuration**
- `QPaintEngineEx` extends `QPaintEngine` with vector-path centric API:
  - Pure virtual core: `fill(const QVectorPath&, const QBrush&)`, `clip(const QVectorPath&, ...)`, `drawPixmap(rect,...)`, `drawImage(rect,...)`.
  - State-change hooks: `penChanged`, `brushChanged`, `opacityChanged`, `transformChanged`, etc.
  - Glyph policy hooks: `requiresPretransformedGlyphPositions`, `shouldDrawCachedGlyphs`.
- Engine flags enum:
  - `DoNotEmulate`: prevent wrapping in emulation engine.
  - `IsEmulationEngine`: marks emulation engine instances.
- `QPaintEngineExPrivate` fields: `QStroker`, `QDashStroker`, `StrokeHandler*`, active stroker pointer, cached stroker pen, `exDeviceRect`.
- Header warning explicitly marks this as non-stable private API.

**Dependencies**
- Private Qt headers: `qpaintengine_p.h`, `qstroker_p.h`, `qpainter_p.h`, `qvectorpath_p.h`.
- Public-facing types from QtGui (`QBrush`, `QPen`, `QRegion`, `QPainterPath`, `QPixmap`, `QImage`).

**Integration role**
- Contract layer between `QPainter` and concrete backend engines (raster, GL, platform engines), centralizing shared behavior in `.cpp` while forcing backends to implement backend-specific primitives/state propagation.
- `QPaintEngineExPrivate` is the shared runtime storage backing those common implementations.

**Risks / edge cases**
- Because this is private API, internal changes across Qt versions can be frequent; downstream/internal users must avoid relying on binary/source stability.
- Backends that fail to implement state-change hooks correctly can desynchronize painter state and rendering output.

**Study notes**
- Treat this header as the interface map; pair each virtual with its default/override behavior in `qpaintengineex.cpp`.
- Keep in mind that `state()` is strongly assumed to be `QPainterState` via `setState()`/casts, so lifecycle/type correctness is critical.

