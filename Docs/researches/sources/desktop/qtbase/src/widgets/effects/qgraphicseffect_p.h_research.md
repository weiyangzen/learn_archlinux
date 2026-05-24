# Research: sources/desktop/qtbase/src/widgets/effects/qgraphicseffect_p.h

Source group: `group-014831-991ac8e13f11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/effects/qgraphicseffect.cpp`
**Purpose**
- Implements the `QGraphicsEffect` runtime: source wrapping (`QGraphicsEffectSource`), cache/pixmap acquisition, invalidation/update flow, and concrete built-in effects (`Colorize`, `Blur`, `DropShadow`, `Opacity`).
- Bridges high-level effect API (`draw()`, `boundingRectFor()`, property setters/signals) to actual pixmap-based rendering.

**Important symbols / configuration**
- Core hooks: `QGraphicsEffect::draw()` (pure virtual), `drawSource()`, `sourcePixmap()`, `sourceBoundingRect()`, `updateBoundingRect()`, `sourceChanged()`.
- Source wrapper cache path: `QGraphicsEffectSource::draw()/pixmap()` + `QPixmapCache` key/state (`m_cachedSystem`, `m_cachedMode`, `m_cachedOffset`).
- Behavior gates:
  - `setEnabled()` toggles effect pass-through vs processed rendering.
  - Device-coordinate pixmap access is only valid in active draw context; code warns for missing device context.
- Effect-specific fast paths:
  - Colorize/opacity/drop-shadow choose logical vs device coordinates to avoid unnecessary scaling.
  - Opacity short-circuits fully transparent / fully opaque cases.

**Dependencies**
- Public/GUI primitives: `QPainter`, `QPixmap`, `QImage`, `QTransform`, `QStyleOption`, `QGraphicsItem`, `QWidget`.
- Private internals: `qgraphicseffect_p.h`, `qgraphicsitem_p.h`, `qdrawhelper_p.h`.
- Filter backends from private pixmap filters (`QPixmapColorizeFilter`, `QPixmapBlurFilter`, `QPixmapDropShadowFilter` via private d-ptrs).

**Integration role**
- Central adapter between `QGraphicsItem`/`QWidget` painting and effect filter implementations.
- Emits property-change signals for Qt property system/animations.
- Manages cache invalidation when source/content/transform/effective bounds change.

**Risks**
- Rendering correctness depends on coordinate-system discipline; using device coordinates outside `draw()` is undefined.
- Cache invalidation policy is nuanced (`InvalidateReason` + pad mode/system) and easy to regress.
- Frequent `sourcePixmap()` use can allocate/copy large pixmaps; performance/memory spikes on animated effects or high-DPI scenes.

**Study notes**
- Trace one full paint path per effect (`draw()` -> `sourcePixmap()` -> filter `draw()`).
- Verify where `QGraphicsItemEffectSourcePrivate::info` is set to understand device-context availability.
- Check interaction with DPR/high-DPI and world-transform reset/restore patterns.

---

### `sources/desktop/qtbase/src/widgets/effects/qgraphicseffect.h`
**Purpose**
- Public Qt Widgets API for graphics effects and built-in effect classes.
- Declares extensibility contract for custom effects (`draw`, `boundingRectFor`, `sourceChanged`).

**Important symbols / configuration**
- `QGraphicsEffect`:
  - `ChangeFlag` (`SourceAttached`, `SourceDetached`, `SourceBoundingRectChanged`, `SourceInvalidated`).
  - `PixmapPadMode` (`NoPad`, `PadToTransparentBorder`, `PadToEffectiveBoundingRect`).
  - `enabled` property + `enabledChanged`.
- Built-ins and properties:
  - `QGraphicsColorizeEffect`: `color`, `strength`.
  - `QGraphicsBlurEffect`: `blurRadius`, `blurHints` (`PerformanceHint`, `QualityHint`, `AnimationHint`).
  - `QGraphicsDropShadowEffect`: `offset`, `xOffset`, `yOffset`, `blurRadius`, `color`.
  - `QGraphicsOpacityEffect`: `opacity`, `opacityMask`.
- Build guard: `QT_REQUIRE_CONFIG(graphicseffect)`.

**Dependencies**
- QtCore/QtGui value types (`QObject`, `QPoint`, `QRect`, `QColor`, `QBrush`) and forward declarations for painter/pixmap/item/widget types.
- PIMPL-based private classes for ABI stability.

**Integration role**
- API surface consumed by app code (`QGraphicsItem::setGraphicsEffect`, `QWidget::setGraphicsEffect`).
- Defines signal/property metadata used by meta-object system, Designer/property bindings, and animations.

**Risks**
- Subclass authors must correctly call `update()` / `updateBoundingRect()`; missing calls cause stale rendering or clipped effects.
- Protected `source()` is marked internal-ish in comments; relying on internals outside intended use is brittle.

**Study notes**
- For custom effects, focus on minimal required overrides and proper invalidation semantics.
- Compare property API here against runtime behavior in `.cpp` to avoid wrong assumptions about coordinate spaces.

---

### `sources/desktop/qtbase/src/widgets/effects/qgraphicseffect_p.h`
**Purpose**
- Private implementation contracts for effect source plumbing and per-effect private state.
- Defines internal cache lifecycle and source attach/detach semantics.

**Important symbols / configuration**
- `QGraphicsEffectSource` private companion API:
  - virtual backend methods (`boundingRect`, `deviceRect`, `draw`, `pixmap`, `effectBoundingRectChanged`, etc.).
  - cache state fields (`m_cachedSystem`, `m_cachedMode`, `m_cachedOffset`, `m_cacheKey`).
- `QGraphicsEffectPrivate::setGraphicsEffectSource()`:
  - handles detach cleanup, cache invalidation, source deletion, and `sourceChanged()` flags.
- Per-effect d-ptrs:
  - Colorize: `QPixmapColorizeFilter*`, `opaque` flag.
  - Blur: `QPixmapBlurFilter*`.
  - DropShadow: `QPixmapDropShadowFilter*`.
  - Opacity: scalar opacity + mask + derived boolean flags.
- Explicit “not part of Qt API” warning.

**Dependencies**
- Private Qt headers: `qobject_p.h`, `qpixmapfilter_p.h`, widgets private globals.
- `QPixmapCache` for effect source pixmap caching.

**Integration role**
- Shared internal contract used by widget/item-specific source implementations (in other files) and by `qgraphicseffect.cpp`.
- Encapsulates ABI-sensitive details away from public headers.

**Risks**
- Private header churn risk: any out-of-tree dependency on these internals is fragile across Qt versions.
- Cache invalidation decisions here directly affect rendering correctness and memory usage.
- Lifetime ownership is manual (`delete source` on swap), so attach/detach ordering must remain exact.

**Study notes**
- Map each virtual in `QGraphicsEffectSourcePrivate` to concrete implementations in item/widget source files.
- Validate all paths that call `effectBoundingRectChanged()` when effect params mutate.

---

### `sources/desktop/qtbase/src/widgets/effects/qpixmapfilter.cpp`
**Purpose**
- Implements internal pixmap filter engine used by graphics effects: base filter, convolution, blur, colorize, and drop shadow.
- Provides pixel-processing algorithms and painter integration fallback paths.

**Important symbols / configuration**
- `QPixmapFilter` base with `FilterType` and virtual `draw()`/`boundingRectFor()`.
- `QPixmapConvolutionFilter`:
  - kernel storage (`setConvolutionKernel`), expanded bounding rect, raster convolution via `convolute(...)`.
- `QPixmapBlurFilter`:
  - radius + hints, bounding expansion via `radiusScale * radius + 1`, `qt_blurImage` backend call.
- `QPixmapColorizeFilter`:
  - grayscale + screen composition + optional strength-based alpha blend.
- `QPixmapDropShadowFilter`:
  - draws offset alpha image, blurs alpha-only, tints with shadow color, composites original on top.

**Dependencies**
- Core paint stack: `QPainter`, `QPixmap`, `QImage`, composition modes.
- Private paint internals: raster engine types, `qt_blurImage`, transform-scale helper.
- Math/utility: `qBound`, `qGray`, fixed-point kernel scaling.

**Integration role**
- Rendering backend for effect classes in `qgraphicseffect.cpp` (via private d-ptr filter objects).
- Encapsulates algorithmic details so effect classes mainly handle scene/device coordinate logic.

**Risks**
- Heavy image conversions/copies (`toImage`, `copy`, temp buffers) can dominate runtime for large/animated content.
- Convolution code uses manual per-pixel loops and edge handling; high regression risk if modified.
- Quality/performance behavior depends on paint engine path and transform/clip constraints (fast path disabled in many cases).

**Study notes**
- Benchmark each filter with high-DPI and animated scenes to understand practical cost.
- Review `convolute()` bounds math carefully before any optimization changes.
- Verify blur radius semantics against device transforms (`qt_scaleForTransform` adjustment).

---

### `sources/desktop/qtbase/src/widgets/effects/qpixmapfilter_p.h`
**Purpose**
- Private declarations for pixmap filter classes used by widgets/effects internals.
- Defines the internal polymorphic interface and concrete filter class APIs.

**Important symbols / configuration**
- `QPixmapFilter` abstract base: `FilterType`, `boundingRectFor`, pure `draw`.
- Concrete private classes:
  - `QPixmapConvolutionFilter` (kernel-based).
  - `QPixmapBlurFilter` (`radius`, `blurHints` from `QGraphicsBlurEffect`).
  - `QPixmapColorizeFilter` (`color`, `strength`).
  - `QPixmapDropShadowFilter` (`offset`, `color`, `blurRadius`).
- Build guard: `QT_REQUIRE_CONFIG(graphicseffect)`.
- Explicit private-header warning (“implementation detail”).

**Dependencies**
- Pulls in Qt Widgets private globals and public `qgraphicseffect.h` for blur-hint enum coupling.
- Uses Qt GUI types (`QPixmap`, `QRectF`, `QPointF`, `QColor` via implementations).

**Integration role**
- Shared internal interface between effect wrappers and filter implementations.
- Keeps public `QGraphicsEffect` API decoupled from low-level filter classes.

**Risks**
- Tight coupling to `QGraphicsBlurEffect::BlurHints` means internal filter API tracks public enum changes.
- As private API, it can change/remove without compatibility guarantees.

**Study notes**
- Track where these classes are instantiated (`qgraphicseffect_p.h`) to understand ownership and lifecycle.
- For extension work, prefer public effect subclassing; avoid depending on this private header in app/library code.

