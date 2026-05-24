# Research: sources/desktop/qtbase/src/gui/painting/qpainter.cpp

Source group: `group-014374-98e719e3a486`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/painting/qpainter.cpp`

### Purpose
Core implementation of `QPainter` and large parts of `QPainterPrivate`: lifecycle (`begin/end`), state stack (`save/restore`), transforms/clipping/composition, text/glyph rendering, and primitive/image/pixmap drawing.  
It is the main adapter from high-level drawing API to backend `QPaintEngine`/`QPaintEngineEx`, including fallback emulation when engine features are missing.

### Important symbols and configuration
- Emulation/feature flags:
  - `QGradient_StretchToDevice`, `QPaintEngine_OpaqueBackground`
  - `QPainterPrivate::updateEmulationSpecifier()`
  - `QPainterPrivate::checkEmulation()` with `QEmulationPaintEngine`
- State and lifecycle:
  - `QPainter::begin()/end()`, `QPainterPrivate::attachPainterPrivate()/detachPainterPrivate()`
  - `QPainterState`, dirty flags, `updateState()/updateStateImpl()`
- Transform pipeline:
  - `viewTransform()`, `hidpiScaleTransform()`, `updateMatrix()`, `updateInvMatrix()`
- Fallback drawing path:
  - `QPainterPrivate::draw_helper()`, `drawStretchedGradient()`, `drawOpaqueBackground()`
- Text/glyph pipeline:
  - `qt_format_text(...)`
  - `drawTextItemDecoration()`, `qt_draw_decoration_for_glyphs()`
  - `drawGlyphRun()`, `drawTextItem()`
- Debug/runtime knobs:
  - `QT_DEBUG_DRAW` compile-time traces
  - `QT_PAINT_FALLBACK_OVERLAY`, `QT_NO_ANTIALIASING` env toggles
- Thread-safety check (debug): `qt_painter_thread_test(...)` warns on unsafe non-GUI-thread painting targets.

### Dependencies
- Public QtGui/QtCore APIs: `QPaintDevice`, `QPaintEngine`, `QImage`, `QPixmap`, `QPainterPath`, `QTextLayout`, `QTransform`, etc.
- Private internals: `qpaintengine_p.h`, `qemulationpaintengine_p.h`, `qfontengine_p.h`, `qtextengine_p.h`, `qstatictext_p.h`, `qglyphrun_p.h`, etc.
- Platform integration/theming: `QPlatformIntegration`, `QPlatformTheme`, `QGuiApplicationPrivate`.
- External helper functions declared `extern` (implemented elsewhere), e.g. `qHasPixmapTexture`, `qt_isExtendedRadialGradient`, `qt_regionToPath`.

### Integration role
- Sits between user-facing painter API and engine backends.
- Negotiates capabilities (`hasFeature`) and routes to:
  - fast native engine paths when supported,
  - emulated or rasterized fallback paths otherwise.
- Maintains coherent painter state across devices (widgets, images, pixmaps, printers, OpenGL-like engines), including HiDPI and redirection offsets.

### Risks / maintenance hotspots
- Emulation complexity: behavior/perf can diverge from native path (extra offscreen `QImage` composition in `draw_helper`).
- State correctness hazards: many temporary mutations (`setPen/setBrush/save/restore`), shared painter attach/detach, dirty-flag bookkeeping.
- Precision/perf tradeoffs:
  - clip reconstruction (`clipRegion()/clipPath()`) is potentially expensive and lossy (region/path conversions, integer rounding).
  - transform rounding for pixmap/image fallback can cause subtle placement differences.
- Thread safety is warning-based in debug, not hard prevention.
- Backend capability matrix is large; regressions are easy when adding features/flags.
- Unsupported formats explicitly rejected (`Format_Indexed8`, `Format_CMYK8888`) at `begin()`.

### Study notes
- Trace this order first: `begin()` → state init → `updateState`/dirty flags → primitive draw path selection (`extended` vs `engine` vs `draw_helper`).
- Build a map of `emulationSpecifier` bits to fallback behavior; this explains most non-obvious branches.
- Cross-read with:
  - `qpainter_p.h` (private state layout),
  - `qpaintengine.h`/`qpaintengine_p.h` (feature flags/contracts),
  - `qemulationpaintengine_p.h` (fallback engine behavior).
- Text path is split: high-level formatting (`qt_format_text`) vs low-level glyph/item painting; study both for rendering/decorations issues.

