# Research: sources/desktop/qtbase/src/gui/painting/qplatformbackingstore.cpp

Source group: `group-014377-f8f9a9bdb066`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/painting/qpixellayout.cpp`
- **Purpose**
  - Implements Qt’s central pixel-format conversion engine for `QImage` formats, including fetch/convert/store paths between 32-bit premultiplied ARGB, 64-bit RGBA, float formats, grayscale/alpha, indexed, RGB30, and CMYK.
- **Important symbols/configuration**
  - Compile-time channel metadata templates: `redWidth/Shift`, `greenWidth/Shift`, `blueWidth/Shift`, `alphaWidth/Shift`, `bitsPerPixel`.
  - Core dispatch tables:
    - `qPixelLayouts[QImage::NImageFormats]` (per-format function pointers + flags)
    - `qStoreFromRGBA64PM[]`
    - `qConvertToRGBA32F[]`, `qFetchToRGBA32F[]`, `qStoreFromRGBA32F[]` (when `QT_CONFIG(raster_fp)`).
  - SIMD-specialized paths (`__SSE2__`, `__ARM_NEON__`, `__loongarch_sx`, SSSE3, LSX).
  - Endianness-sensitive code (`Q_BYTE_ORDER`) for `RGBA8888`/`RGBX8888` and swapping.
- **Dependencies**
  - `qdrawhelper_p.h` (dither matrix, helpers), `qpixellayout_p.h` (layout types + helpers), `qrgba64_p.h`, `qsimd_p.h`, `qcmyk_p.h`.
- **Integration role**
  - Runtime conversion backend for raster painting/composition pipelines; other components use `qPixelLayouts` function pointers instead of hardcoding per-format logic.
- **Risks**
  - Table/index coupling risk: `qPixelLayouts` and related arrays must exactly track `QImage::Format` enum ordering (guarded by `static_assert`).
  - Precision/alpha semantics risk around premultiply/unpremultiply, dithering, and low-bit alpha formats.
  - Architecture divergence risk: scalar vs SIMD paths may differ subtly.
  - Endianness/channel-order bugs are easy to introduce in new formats.
- **Study notes**
  - Start from `QPixelLayout` struct in header, then inspect `qPixelLayouts` entries to understand each format path.
  - Follow one representative route: `fetchToARGB32PM` -> internal conversion -> `storeFromARGB32PM`.

---

### `sources/desktop/qtbase/src/gui/painting/qpixellayout_p.h`
- **Purpose**
  - Private interface defining pixel-conversion primitives, function-pointer typedefs, `QPixelLayout` descriptor, and extern conversion tables.
- **Important symbols/configuration**
  - `QtPixelOrder` (`PixelOrderRGB/BGR`), RGB30 conversion helpers:
    - `qConvertArgb32ToA2rgb30`, `qConvertRgb32ToRgb30`, `qConvertA2rgb30ToArgb32`, `qConvertA2rgb30ToRgb64`, `qConvertRgb64ToRgb30`.
  - `qRepremultiply<Shift>` templates for alpha-precision reduction handling.
  - `RGBA2ARGB` / `ARGB2RGBA` differ by endianness.
  - `UNALIASED_CONVERSION_LOOP` macro to optimize alias/non-alias loops.
  - `QPixelLayout` struct with fetch/convert/store function pointers.
- **Dependencies**
  - Core Qt GUI types (`QImage`, `QRgba64`, `QRgbaFloat16/32`) and core containers.
- **Integration role**
  - Contract layer between format-agnostic raster code and format-specific implementations in `qpixellayout.cpp`.
- **Risks**
  - This is private ABI-like glue: incorrect function pointer assignment can break many formats at once.
  - Macro/template heavy code can hide subtle precision/order bugs.
- **Study notes**
  - Treat this as the schema; `qpixellayout.cpp` is the data+implementation filling that schema.

---

### `sources/desktop/qtbase/src/gui/painting/qplatformbackingstore.cpp`
- **Purpose**
  - Base QPA backing-store implementation: default no-op raster flush, default QRhi-based flush/texture path, and per-surface-type RHI lifecycle management.
- **Important symbols/configuration**
  - Logging category: `lcQpaBackingStore`.
  - `QPlatformBackingStorePrivate::surfaceSupport` map keyed by `QSurface::SurfaceType`, storing:
    - `QBackingStoreRhiSupport rhiSupport`
    - `QBackingStoreDefaultCompositor compositor`.
  - `QPlatformTextureList` implementation and lock signaling.
  - Device-loss recovery in `graphicsDeviceReportedLost()`.
- **Dependencies**
  - `QWindow`, `QBackingStore`, QRhi support/compositor private classes, QObject private infra.
- **Integration role**
  - Shared base for platform plugins; bridges backing-store content to GPU composition via QRhi when enabled.
- **Risks**
  - Device-loss path must fully reinitialize; partial reset can leave stale resources.
  - Surface-type keyed map means behavior may differ when window surface type changes.
  - Texture list locking is cooperative, not hard synchronization.
- **Study notes**
  - Compare subclass overrides of `flush()`, `toImage()`, and `toTexture()` in platform backends.

---

### `sources/desktop/qtbase/src/gui/painting/qplatformbackingstore.h`
- **Purpose**
  - Public QPA-facing declarations for backing store abstraction and texture list used by platform integrations.
- **Important symbols/configuration**
  - `QPlatformBackingStoreRhiConfig` (`Api`: OpenGL/Metal/Vulkan/D3D11/D3D12/Null, enable/debug flags).
  - `QPlatformTextureList` with flags (`StacksOnTop`, `TextureIsSrgb`, `NeedsPremultipliedAlphaBlending`, `MirrorVertically`).
  - `QPlatformBackingStore` virtual API:
    - paint lifecycle (`beginPaint/endPaint`)
    - CPU flush (`flush`) and GPU flush (`rhiFlush`)
    - content extraction (`toImage`, `toTexture`)
    - `resize`, `scroll`, RHI helpers (`createRhi`, `rhi`, device-lost handling).
- **Dependencies**
  - QtGui/QtCore primitives; QRhi forward declarations.
- **Integration role**
  - Core contract implemented by platform-specific backing stores (e.g., raster or GPU-aware backends).
- **Risks**
  - Subclasses must align premultiplication/swizzle/flip semantics with compositor expectations.
  - API is QPA/internal-facing and can change across Qt versions.
- **Study notes**
  - Read with cpp to see which methods are optional vs expected to be overridden.

---

### `sources/desktop/qtbase/src/gui/painting/qpolygon.cpp`
- **Purpose**
  - Implements `QPolygon`/`QPolygonF` operations: construction, mutation, translation, bounding boxes, point-in-polygon tests, boolean ops, conversion, streaming/debug.
- **Important symbols/configuration**
  - `qt_polygon_isect_line()` winding contribution helper (scan-conversion style intersection logic).
  - `containsPoint()` supports `Qt::WindingFill` and odd-even rule.
  - Set operations (`united/intersected/subtracted/intersects`) delegate to `QPainterPath`.
- **Dependencies**
  - `QPainterPath`, `QTransform`, `QVariant`, stream/debug facilities.
- **Integration role**
  - Geometry utility used across painting/path workflows; integer and float polygon containers with convenience APIs.
- **Risks**
  - Varargs `setPoints/putPoints` are type-unsafe.
  - `containsPoint` depends on floating comparisons and edge handling (horizontal edges skipped intentionally).
  - Boolean ops can be expensive due to path conversion.
- **Study notes**
  - For correctness questions, compare with `qpainterpath` internals since polygon boolean ops are path-backed.

---

### `sources/desktop/qtbase/src/gui/painting/qpolygon.h`
- **Purpose**
  - Declares `QPolygon` and `QPolygonF` container classes and inline helpers.
- **Important symbols/configuration**
  - Both inherit `QList<QPoint>` / `QList<QPointF>`.
  - Exported methods are mostly out-of-line to avoid broad MSVC template exports.
  - Supports conversion (`toPolygonF`, `toPolygon`), geometric ops, contains/intersects/set-ops, streaming and debug operators.
- **Dependencies**
  - QtCore list/point/rect types; forward declarations for QVariant/transform.
- **Integration role**
  - Public API surface used by painting and app code for polygonal geometry.
- **Risks**
  - Inheritance from `QList` implies list semantics (not a dedicated geometry storage type).
  - `toPoint()` conversion in `QPolygonF::toPolygon()` can lose precision.
- **Study notes**
  - Behavior details live in cpp; header mainly exposes API shape and inline wrappers.

---

### `sources/desktop/qtbase/src/gui/painting/qrasterbackingstore.cpp`
- **Purpose**
  - Concrete raster-surface backing store using a `QImage` as paint target.
- **Important symbols/configuration**
  - `format()` chooses `Format_ARGB32_Premultiplied` when window format has alpha, else `Format_RGB32`.
  - `beginPaint()` lazily reallocates image by requested size × native DPR, clears updated region to transparent for alpha formats.
  - `scroll()` performs in-image region scroll via `qt_scrollRectInImage` for `RasterSurface`.
- **Dependencies**
  - `QPlatformBackingStore` base, `QPainter`, `QPlatformWindow` handle for DPR.
- **Integration role**
  - Default CPU backing implementation for raster windows; feeds `toImage()` into higher-level flush/composition.
- **Risks**
  - DPR scaling/rounding interactions can cause subtle off-by-one behavior.
  - `scroll()` uses bounding rect of region (not per-rect scroll), which may copy extra pixels.
- **Study notes**
  - Pair with platform flush path to see how this image reaches screen/native buffers.

---

### `sources/desktop/qtbase/src/gui/painting/qrasterbackingstore_p.h`
- **Purpose**
  - Private declaration of `QRasterBackingStore`.
- **Important symbols/configuration**
  - Overrides: `resize`, `scroll`, `beginPaint`, `paintDevice`, `toImage`.
  - Protected `format()` for subclass customization.
  - State: `QImage m_image`, `QSize m_requestedSize`.
- **Dependencies**
  - QPA backingstore header, Qt global private header.
- **Integration role**
  - Internal class used by raster platform paths; not public API.
- **Risks**
  - Private header: version-to-version compatibility not guaranteed.
- **Study notes**
  - Minimal header; implementation details are in cpp.

---

### `sources/desktop/qtbase/src/gui/painting/qrasterdefs_p.h`
- **Purpose**
  - Internal FreeType-derived raster/glyph type definitions and callback interfaces used by Qt’s font rasterization internals.
- **Important symbols/configuration**
  - Core QT_FT types: `QT_FT_Vector`, `QT_FT_BBox`, `QT_FT_Bitmap`, `QT_FT_Outline`.
  - Pixel/glyph enums: `QT_FT_Pixel_Mode`, `QT_FT_Glyph_Format`.
  - Raster flags and API contracts: `QT_FT_RASTER_FLAG_*`, `QT_FT_Raster_Params`, `QT_FT_Raster_Funcs`, span callbacks.
  - Includes deprecated compatibility macros (`qt_ft_*` aliases).
- **Dependencies**
  - Uses `QT_FT_BEGIN_HEADER`/`QT_FT_END_HEADER` conventions from Qt’s FreeType integration layer.
- **Integration role**
  - Shared internal ABI-like definitions between rasterizer components; mirrors historical FreeType interfaces.
- **Risks**
  - Large legacy surface with many macros/aliases; easy to misuse deprecated flags/types.
  - Comments indicate some callbacks/paths are deprecated or effectively unimplemented.
- **Study notes**
  - Treat as foundational type spec, not active algorithm code; follow usage sites to understand runtime behavior.

