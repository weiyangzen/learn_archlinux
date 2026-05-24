# Research: sources/desktop/qtbase/src/gui/painting/qpaintengine_blitter.cpp

Source group: `group-014372-a6bee95c53c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/painting/qpaintdevice.h`
- **Purpose:** Public abstract base for paint targets used by `QPainter`; exposes device metrics and paint-engine binding.
- **Important symbols/configuration:**  
  - `QPaintDevice::PaintDeviceMetric` (size, DPI, color depth, DPR metrics).  
  - `paintEngine()` is pure virtual; subclasses must provide backend engine.  
  - `metric(PaintDeviceMetric)` is virtual metric query hook.  
  - `painters` (`ushort`) tracks active painter count (`paintingActive()`).  
  - High-DPI helpers: `devicePixelRatioFScale()`, `encodeMetricF()`, encoded DPR metric enums (`...EncodedA/B`).
- **Dependencies:** `QtGui` globals/window defs, `QRect`, forward-declared `QPaintEngine`, friendship with `QPainter` internals and platform/font classes.
- **Integration role:** Contract layer between paint devices (`QImage`, `QPixmap`, widgets, printers, custom devices) and `QPainter`/`QPaintEngine`.
- **Risks:**  
  - Subclasses must return consistent metric values; incorrect DPR/DPI causes scaling/rendering bugs.  
  - `encodeMetricF()` relies on binary reinterpretation of `double` into two `qint32` parts.
- **Study notes:** Trace how concrete devices override `metric()` and `paintEngine()`; verify DPR path now prefers encoded floating DPR metrics.

## `sources/desktop/qtbase/src/gui/painting/qpaintdevice.qdoc`
- **Purpose:** API documentation/spec for `QPaintDevice` behavior and metric semantics.
- **Important symbols/configuration:** Documents all metric enum values, including Qt 6.8 `PdmDevicePixelRatioF_EncodedA/B`.
- **Dependencies:** Conceptual linkage to `QPainter`, `QPaintEngine`, `QGuiApplication`.
- **Integration role:** Defines expected subclass behavior (implement `paintEngine()`, optionally `metric()` for fractional DPR).
- **Risks:**  
  - If implementation and docs drift (especially DPR encoding path), backend authors may implement wrong metric behavior.  
  - Notes that paint devices require `QGuiApplication` before creation.
- **Study notes:** Treat this as normative for backend implementers; compare docs to actual code paths in `qpaintdevice.cpp`/engine metric readers.

## `sources/desktop/qtbase/src/gui/painting/qpaintengine.cpp`
- **Purpose:** Core default implementations for `QPaintEngine` operations and text item accessors.
- **Important symbols/configuration:**  
  - `QTextItem` accessors (`ascent`, `descent`, `width`, `text`, `font`, flags).  
  - Default shape/image/text fallbacks: `drawPolygon` overload bridging, `drawPoints`, `drawRects`, `drawEllipse`, `drawImage`, `drawTiledPixmap`, `drawTextItem`.  
  - Engine lifecycle helpers: `syncState()`, `setPaintDevice()`, system clip/rect plumbing, pixmap creation helpers.
- **Dependencies:** `qpainter_p`, `qpaintengine_p`, text/font internals, platform pixmap integration (`QPlatformPixmap`, `QGuiApplicationPrivate::platformIntegration()`).
- **Integration role:** Shared behavior for all engine subclasses; provides fallback rendering when specific primitives are not overridden.
- **Risks:**  
  - Recursion guard for polygon overloads uses process-global static pointer (`qt_polygon_recursion`), potentially fragile under concurrency/reentrancy.  
  - Fallback path conversions (int↔float, path conversion) can impact precision/performance.  
  - `drawPath` only warns if feature bit says supported but function not implemented.
- **Study notes:** For custom engines, identify which virtuals must be overridden to avoid slow fallback chains and warnings.

## `sources/desktop/qtbase/src/gui/painting/qpaintengine.h`
- **Purpose:** Public `QPaintEngine` interface and state contract used by `QPainter`.
- **Important symbols/configuration:**  
  - Feature bits (`PaintEngineFeature`), dirty flags (`DirtyFlag`), polygon modes, engine `Type`.  
  - Required virtuals: `begin`, `end`, `updateState`, `drawPixmap`, `type`; many optional virtual drawing ops.  
  - `QPaintEngineState` getter API for dirty-state updates.
- **Dependencies:** `QPainter`, `QPen`, `QBrush`, `QTransform`, regions/paths/images/pixmaps; private friend access by painter/platform code.
- **Integration role:** Central polymorphic boundary across raster, blitter, OpenGL/printing, and custom engines.
- **Risks:**  
  - Engines that fail to honor all dirty flags in `updateState()` can render stale state.  
  - Feature bits must match actual capability; over-reporting can break rendering correctness.
- **Study notes:** Map each dirty flag to concrete backend update code (especially raster/blitter) to understand lazy state propagation.

## `sources/desktop/qtbase/src/gui/painting/qpaintengine_blitter.cpp`
- **Purpose:** Blitter-backed paint engine implementation that opportunistically accelerates raster operations via `QBlittable`.
- **Important symbols/configuration:**  
  - `CapabilitiesToStateMask` maps `QBlittable::Capabilities` + current painter state to “can accelerate” decisions.  
  - `QBlitterPaintEnginePrivate` state tracking methods (`update*State`), lock/unlock management, clip-aware fast paths.  
  - Accelerated ops: solid/alpha fill rect, pixmap draw (incl. opacity), cached glyph draw.
- **Dependencies:** Private raster engine (`QRasterPaintEngine`), `QBlittable`, `QBlittablePlatformPixmap`, painter private state/clip data.
- **Integration role:** Hybrid engine: uses blitter for supported fast paths and falls back to raster engine with overlay marking.
- **Risks:**  
  - Correctness depends on precise state-mask logic; subtle mismatches can cause wrong fast-path selection.  
  - Manual clip/transform math in `clipAndDrawPixmap` and texture-fill loops is bug-prone.  
  - Frequent lock/unlock transitions may affect performance or synchronization behavior.
- **Study notes:** Follow when it calls raster fallback and how overlay mark/unmark keeps mixed rendering coherent.

## `sources/desktop/qtbase/src/gui/painting/qpaintengine_blitter_p.h`
- **Purpose:** Private declaration of `QBlitterPaintEngine` API/overrides.
- **Important symbols/configuration:**  
  - Declares blitter type (`type() -> Blitter`).  
  - Override set mirrors accelerated/fallback split: state-change hooks + drawing functions + glyph caching.
- **Dependencies:** `qpaintengine_raster_p.h`, private Qt GUI internals; guarded by `#ifndef QT_NO_BLITTABLE`.
- **Integration role:** Declares extension point used by platform pixmap/backing implementations that support blitting.
- **Risks:** Private header stability warning applies; internal API may change across Qt versions.
- **Study notes:** Use with `.cpp` to track which methods are pass-through vs capability-gated acceleration.

## `sources/desktop/qtbase/src/gui/painting/qpaintengine_p.h`
- **Purpose:** Shared private data container and helpers for `QPaintEngine`.
- **Important symbols/configuration:**  
  - `QPaintEnginePrivate` fields for target device, system clip, system viewport/transform.  
  - `updateSystemClip()` composes base clip with system transform/viewport.  
  - `systemStateChanged()` virtual hook for subclasses (notably raster) to react.
- **Dependencies:** `QRegion`, `QTransform`, `QPaintDevice`, private object macros.
- **Integration role:** Internal base for engine-specific private classes; centralizes system clip semantics.
- **Risks:** Complex system clip transform/viewport interactions; incorrect hook handling can desync effective clipping.
- **Study notes:** Correlate with raster `systemStateChanged()` to see how system clip becomes concrete clip spans/device rect.

## `sources/desktop/qtbase/src/gui/painting/qpaintengine_raster.cpp`
- **Purpose:** Main software raster paint engine implementation with extensive optimized paths and fallback rasterization.
- **Important symbols/configuration:**  
  - Initialization of rasterizer, clip base, stroker, glyph cache format, image/brush span data.  
  - State update pipeline: `penChanged/brushChanged/...`, `updatePen`, `updateBrush`, `updateRasterState`.  
  - Core rendering paths: rects/polygons/ellipses/images/pixmaps/tiled pixmaps/text/glyphs/points/lines.  
  - Clipping subsystem (`QClipData`, span intersection, clip ops).  
  - Gradient cache (`QGradientCache`) and span blending strategy (`QSpanData` with clipped/unclipped blend funcs).
- **Dependencies:** Large private stack: rasterizer/freetype gray raster, draw helpers, glyph caches, texture/cache internals, platform pixmap/image internals.
- **Integration role:** Default full-featured software backend; also fallback target for other engines (including blitter).
- **Risks:**  
  - High complexity and many fast-path predicates; precision/rounding edge cases under transforms and huge coordinates.  
  - Manual memory management in span/clip/raster pool allocations and reallocation loops.  
  - Performance-sensitive branches (clip complexity, antialiasing, composition mode) can regress easily.
- **Study notes:** Study by pipeline: state dirtying → ensure/update methods → primitive dispatch → span blend callback. Focus on image/text fast paths and clipping decisions first.

## `sources/desktop/qtbase/src/gui/painting/qpaintengine_raster_p.h`
- **Purpose:** Private declarations for raster engine internals (`QRasterPaintEngine`, state, private helpers, clip/raster buffer types).
- **Important symbols/configuration:**  
  - `QRasterPaintEngineState`: cached pen/brush span data, stroker flags, opacity, transform hints, clip ownership.  
  - `QRasterPaintEnginePrivate`: rasterize helpers, image fast-path predicates, clip access, device rectangles.  
  - `QClipData`: span-based clip representation with rect/region modes.  
  - `QRasterBuffer`: raw destination buffer metadata and bitmap colorization.
- **Dependencies:** `qpaintengineex_p`, draw helper/rasterizer/stroker/texture cache internals, painter private state.
- **Integration role:** Structural backbone for raster implementation in `.cpp`; encapsulates performance-critical data layout.
- **Risks:**  
  - Private ABI instability.  
  - Ownership flags (`has_clip_ownership`) and manual realloc can leak/corrupt if misused.
- **Study notes:** Keep this header open while reading `.cpp`; it defines nearly all state fields used in hot paths and explains many implicit invariants.

