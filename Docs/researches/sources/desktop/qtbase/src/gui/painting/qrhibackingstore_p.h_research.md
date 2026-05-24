# Research: sources/desktop/qtbase/src/gui/painting/qrhibackingstore_p.h

Source group: `group-014378-328259b13718`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/painting/qrasterizer.cpp`
- **Purpose**: Core software rasterization engine that converts outlines, painter paths, and thick lines into scanline spans (`QT_FT_Span`) for blending.
- **Important symbols/config**:
  - Fixed-point math macros/types (`QScFixed`, `QScFixedMultiply`, `FTPosToQScFixed`) drive deterministic geometry math.
  - `QSpanBuffer` batches spans (`SPAN_BUFFER_SIZE=256`) and flushes via `ProcessSpans`.
  - `QScanConverter` builds/scan-converts edges (`Line`, `Intersection`) with fill-rule mask (`WindingFill` vs odd-even).
  - Dual scan path: small edge sets use active-edge sorting; large sets use chunked intersection trees (`CHUNK_SIZE=64`).
  - `QRasterizer::rasterizeLine()` has separate AA vs aliased pipelines and robust clipping/safe division helpers.
- **Dependencies**: `qrasterizer_p.h`, `qdrawhelper_p.h` (`ProcessSpans`, FT structs), `QPainterPath`, `QDataBuffer`, Qt math/utils.
- **Integration role**: Backend bridge between vector geometry and low-level paint engines; emits clipped coverage spans consumed by draw helpers/compositors.
- **Risks**:
  - Numerically dense fixed-point logic + clipping edge cases (overflow, rounding boundaries, off-by-one at clip edges).
  - Heavy branching in AA line path; hard to modify safely without visual regressions.
  - Manual memory management (`realloc/free` for intersections) demands careful invariants.
- **Study notes**:
  - Start from `begin()/mergeLine|mergeCurve()/end()` flow in `QScanConverter`.
  - Compare `scanConvert<true/false>` and chunk path behavior for performance intuition.
  - Trace fill-rule handling via `m_fillRuleMask` and winding transitions.

## `sources/desktop/qtbase/src/gui/painting/qrasterizer_p.h`
- **Purpose**: Private API declaration for `QRasterizer`.
- **Important symbols/config**:
  - Public-ish internal methods: `setAntialiased`, `setClipRect`, `initialize(ProcessSpans, void*)`, `rasterize(...)`, `rasterizeLine(...)`.
  - PIMPL via `QRasterizerPrivate *d`.
- **Dependencies**: `qdrawhelper_p.h` (`ProcessSpans`), `qrasterdefs_p.h` (`QT_FT_Outline`), `QPainter`.
- **Integration role**: Contract used by GUI painting internals to feed geometry into raster span generation.
- **Risks**: Private header stability warning; ABI/API can change between Qt versions.
- **Study notes**: Pair with `qrasterizer.cpp`; header is intentionally minimal and behavior lives in implementation.

## `sources/desktop/qtbase/src/gui/painting/qrbtree_p.h`
- **Purpose**: Internal generic red-black tree with node recycling.
- **Important symbols/config**:
  - `QRBTree<T>::Node` holds `data`, `parent/left/right`, `red`.
  - Structural ops: `rotateLeft/Right`, `update` (insert fixup), `rebalance` (delete fixup), `swapNodes`, `detach`.
  - API includes ordered insertion helpers (`attachBefore/After`), traversal (`next/previous`), and `order(...)` comparison by in-order position.
  - Free-list reuse via `newNode()/deleteNode()`.
- **Dependencies**: Qt core containers/assertions (`QList`, `Q_ASSERT`, `qSwap`).
- **Integration role**: Reusable ordered container primitive for internal painting/GUI subsystems needing stable node identities.
- **Risks**:
  - Complex pointer surgery; subtle corruption bugs possible if invariants break.
  - `Node` destructor recursive deletion can be deep (mitigated for free list in tree dtor only).
- **Study notes**:
  - Verify invariants via `validate()` and understand black-depth/red-property helpers.
  - Deletion path (`detach` + `rebalance`) is highest-complexity region.

## `sources/desktop/qtbase/src/gui/painting/qregion.cpp`
- **Purpose**: Full implementation of `QRegion` geometry operations, serialization, polygon/bitmap conversion, and region algebra.
- **Important symbols/config**:
  - `QRegionPrivate` stores y-x banded rect decomposition (`numRects`, `rects`, `extents`, `innerRect`/`innerArea` cache).
  - Core boolean ops built around X11-derived algorithms: `miRegionOp`, `miUnionO`, `miIntersectO`, `miSubtractO`, `miCoalesce`.
  - Fast-path heuristics: contains/within checks, append/prepend/merge of compatible bands before generic ops.
  - Polygon conversion pipeline (`PolygonRegion`) uses edge table/AET scan conversion (even-odd or winding).
  - `qt_bitmapToRegion()` scans monochrome bitmap runs into region spans.
  - `qt_regionToPath()` reconstructs path contours from region rectangles via segment linking/merging.
- **Dependencies**: `QRect/QPolygon/QPainterPath/QBitmap/QImage/QDataStream/QVariant`, platform Win32 HRGN APIs (conditional).
- **Integration role**: Central clip-region and damage-region implementation used by painting/widget/window-system paths.
- **Risks**:
  - Large legacy algorithm surface; many correctness assumptions about sorted non-overlapping rectangles.
  - Memory and aliasing sensitivity during region ops (explicit iterator-validity handling in `miRegionOp`).
  - Extreme polygon sizes guarded but still potentially expensive.
- **Study notes**:
  - Learn internal invariant: rectangles are maximal-width, y-major then x-minor sorted, banded by shared top/bottom.
  - Read fast paths in `united/intersected/subtracted/xored` before diving into `miRegionOp`.
  - `innerRect` is an optimization hint (strict containment shortcut), not full region descriptor.

## `sources/desktop/qtbase/src/gui/painting/qregion.h`
- **Purpose**: Public `QRegion` API declaration.
- **Important symbols/config**:
  - Constructors for rect/ellipse/polygon/bitmap regions; implicit sharing with `QRegionData`.
  - Set operations (`united/intersected/subtracted/xored`, operators).
  - Iteration API over canonical rectangle decomposition.
  - `setRects(QSpan<const QRect>)` and `rects()` span-based interface.
  - Platform conversion on Windows: `toHRGN/fromHRGN`.
- **Dependencies**: QtCore atomics/rect/span/datastream, QtGui globals/windowdefs.
- **Integration role**: User-facing region type for clipping, repaint areas, and geometry set ops across Qt GUI.
- **Risks**: Correctness/performance of callers depends on honoring `setRects()` ordering/non-overlap constraints.
- **Study notes**: Keep separation clear between public API here and algorithmic internals in `qregion.cpp`.

## `sources/desktop/qtbase/src/gui/painting/qrgb.h`
- **Purpose**: Low-level 32-bit ARGB utility definitions and helpers.
- **Important symbols/config**:
  - `QRgb` typedef, channel extractors (`qRed/qGreen/qBlue/qAlpha`), constructors (`qRgb/qRgba`).
  - Grayscale helpers (`qGray`, `qIsGray`).
  - Premultiply/unpremultiply (`qPremultiply`, `qUnpremultiply`) with lookup table `qt_inv_premul_factor`.
- **Dependencies**: Minimal QtGui/processor headers.
- **Integration role**: Fundamental pixel primitive used broadly in image/painter pipelines.
- **Risks**: Assumes 8-bit channels packed into 32-bit integer; misuse with non-ARGB layouts causes silent errors.
- **Study notes**: `qUnpremultiply` has optimized alpha 0/255 fast paths and rounding behavior chosen for reversibility.

## `sources/desktop/qtbase/src/gui/painting/qrgba64.h`
- **Purpose**: 64-bit RGBA value type (4x16-bit channels) with conversion and alpha math.
- **Important symbols/config**:
  - `QRgba64` stores channels in endian-aware shift layout to keep logical RGBA order stable.
  - Constructors from 64-bit, 16-bit channels, 8-bit channels, and ARGB32.
  - Conversion methods: `toArgb32()`, `toRgb16()`, 8-bit and 16-bit channel accessors.
  - Premultiply/unpremultiply with separate 32-bit/64-bit implementations by word size.
  - `qHash` friend for hashing compatibility.
- **Dependencies**: Qt hash/processordetection utilities.
- **Integration role**: High-precision color transport for modern rendering and compositing paths.
- **Risks**: Endianness and arithmetic-rounding details are easy to break if refactored casually.
- **Study notes**: Track how rounding constants ensure stable round-trips and premul/unpremul consistency.

## `sources/desktop/qtbase/src/gui/painting/qrgba64.qdoc`
- **Purpose**: API documentation for `QRgba64`.
- **Important symbols/config**: Documents constructors/converters, component access, premultiply helpers, and related free functions.
- **Dependencies**: qdoc metadata only.
- **Integration role**: Developer-facing contract and behavior description.
- **Risks**: Documentation drift risk if implementation changes without qdoc updates.
- **Study notes**: Good quick reference for expected semantics (especially conversion/premultiply intent).

## `sources/desktop/qtbase/src/gui/painting/qrgba64_p.h`
- **Purpose**: Private optimized helpers for `QRgba64` blending/interpolation/alpha scaling.
- **Important symbols/config**:
  - SIMD-specialized paths for SSE2, ARM NEON, LoongArch SX; scalar fallbacks.
  - Core helpers: `multiplyAlpha65535/255`, `interpolate255/65535`, `addWithSaturation`, `toArgb32`, `toRgba8888`, `rgbBlend`, `blend_pixel`.
  - Uses `Q_DECL_VECTORCALL`, architecture feature guards.
- **Dependencies**: `qrgba64.h`, `qdrawhelper_p.h`, SIMD headers via `qsimd_p.h`.
- **Integration role**: Hot-path pixel math backing composition routines in raster paint engine.
- **Risks**:
  - Cross-architecture parity/rounding mismatch potential.
  - SIMD code is performance-critical and difficult to validate without exhaustive tests.
- **Study notes**:
  - Compare SIMD and scalar formulas to confirm identical math intent.
  - Focus on alpha handling in `blend_pixel` for premultiplied correctness.

## `sources/desktop/qtbase/src/gui/painting/qrgbafloat.h`
- **Purpose**: Template floating-point RGBA container (`qfloat16`/`float`) with normalized conversions and premul math.
- **Important symbols/config**:
  - `template<typename F> class QRgbaFloat`, aliases `QRgbaFloat16` and `QRgbaFloat32`.
  - `FastType` switches to float when half-precision multiply is slow/unavailable.
  - Constructors from 8/16-bit channels and ARGB32; channel getters/setters; normalized clamps; 8/16-bit conversion.
  - `premultiplied()/unpremultiplied()` and equality ops.
- **Dependencies**: `qfloat16`, STL `<algorithm>/<type_traits>`.
- **Integration role**: HDR/wide-gamut or linear workflows needing float-channel color math.
- **Risks**: Precision/rounding differences across `qfloat16` vs float paths; clamp and round semantics affect reproducibility.
- **Study notes**: `unpremultiplied()` returns zero when alpha <= 0; watch this in pipelines expecting NaN/inf propagation.

## `sources/desktop/qtbase/src/gui/painting/qrgbafloat.qdoc`
- **Purpose**: API documentation for `QRgbaFloat` template and aliases.
- **Important symbols/config**: Documents conversion, normalization, integer exports, premultiply behavior.
- **Dependencies**: qdoc only.
- **Integration role**: Public semantic guide for float color users.
- **Risks**: Same doc/impl drift risk.
- **Study notes**: Confirms intended normalized range behavior and alias meaning (`16` vs `32`).

## `sources/desktop/qtbase/src/gui/painting/qrhibackingstore.cpp`
- **Purpose**: `QRasterBackingStore` subclass integrating backing-store flush with QRhi-based GPU presentation.
- **Important symbols/config**:
  - `flush(...)` lazily creates RHI backend based on `QWindow::surfaceType()` (OpenGL/Metal/D3D11/Vulkan).
  - Uses source DPR from backing store’s window, and transform factor from platform window DPR.
  - Calls `rhiFlush(...)` with empty texture list and translucency inferred from backing image alpha.
  - `format()` upgrades to alpha-capable format when needed for render-to-texture widgets.
- **Dependencies**: `qrhibackingstore_p.h`, `qplatformwindow`, `qimage_p.h`, platform RHI config APIs.
- **Integration role**: Bridge from CPU-raster backing image to GPU composition/output in modern Qt platform backends.
- **Risks**:
  - DPR/source-transform handling is subtle; mismatches can produce scaling artifacts.
  - Surface-type switch assumes known APIs (`Q_UNREACHABLE()` default).
- **Study notes**: Follow comments around DPR conversion; this is key to correct high-DPI behavior.

## `sources/desktop/qtbase/src/gui/painting/qrhibackingstore_p.h`
- **Purpose**: Private declaration of `QRhiBackingStore`.
- **Important symbols/config**:
  - Inherits `QRasterBackingStore`.
  - Overrides `flush(...)` and `format()`.
- **Dependencies**: `qrasterbackingstore_p.h`.
- **Integration role**: Internal type used by platform plugins/GUI internals for RHI-backed flushing.
- **Risks**: Private API volatility across Qt versions.
- **Study notes**: Implementation details are entirely in `qrhibackingstore.cpp`.

