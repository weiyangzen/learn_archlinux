# Research: sources/desktop/qtbase/src/gui/painting/qpagedpaintdevice.cpp

Source group: `group-014371-89a187420678`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/gui/painting/qimageeffects.cpp`
- **Purpose:** Implements in-place image blur (`expblur`) and 2x downscale helper (`qt_halfScaled`) used by Qt painting effects.
- **Important symbols/config:** `expblur<aprec,zprec,alphaOnly>`, `qt_blurrow`, `qt_blurinner(_alphaOnly)`, `qt_blurImage(...)` overloads, `transposed` mode, `improvedQuality` double-pass option.
- **Dependencies:** `QImage`, `QPainter`, `qmath` (`qPow`, `qRound`), `qmemrotate` 90/270 helpers for separable 2-pass blur via transpose.
- **Integration role:** Backend utility called by higher-level blur/shadow effects; handles ARGB32/RGB32 and grayscale/indexed paths with format conversion when needed.
- **Risks:** Fixed-point math and bit shifts are precision-sensitive; endianness handling (`alphaIndex`) and raw pixel pointer casting can break on format misuse; extra rotate buffers increase memory traffic.
- **Study notes:** Follow flow: pre-scale for large radius -> horizontal blur -> rotate -> horizontal blur again -> rotate back/deliver transposed.

### FILE: `sources/desktop/qtbase/src/gui/painting/qimagescale.cpp`
- **Purpose:** Core smooth image scaling implementation (Imlib2-derived), including alpha-aware and RGB-only area sampling.
- **Important symbols/config:** `QImageScaleInfo`, `qimageCalcXPoints/YPoints/Apoints`, `qSmoothScaleImage`; mode dispatch via `xup_yup`; format-specific paths for 32-bit, `QRgba64`, and `QRgbaFloat32`.
- **Dependencies:** `qimagescale_p.h`, drawhelper interpolation macros/functions, SIMD backends (`sse4/lsx/neon`) via runtime `qCpuHasFeature`, Qt threadpool segmenting.
- **Integration role:** Main software scaler for `QImage` smooth resizing in Qt GUI raster stack.
- **Risks:** Heavy manual memory management (`new[]`/`delete[]`), integer accumulation/shift complexity, many architecture-specific branches increase maintenance/testing surface.
- **Study notes:** Understand 4 scale quadrants (`up/up`, `up/down`, `down/up`, `down/down`) and how `xapoints/yapoints` encode interpolation vs area weights.

### FILE: `sources/desktop/qtbase/src/gui/painting/qimagescale_lsx.cpp`
- **Purpose:** LoongArch LSX SIMD acceleration for three down/up mixed scaling kernels.
- **Important symbols/config:** Templated `qt_qimageScaleAARGBA_*_lsx<RGB>` and SIMD helper; explicit template instantiations for `RGB=false/true`.
- **Dependencies:** `qimagescale_p.h`, LoongArch drawhelper intrinsics, `QT_COMPILER_SUPPORTS_LSX`.
- **Integration role:** Optional fast path chosen in `qimagescale.cpp` when LSX CPU feature is available.
- **Risks:** Intrinsic-level packing/saturation logic is easy to get subtly wrong; correctness parity with scalar/SSE/NEON must be continuously verified.
- **Study notes:** Compare one kernel against scalar equivalent line-by-line to validate shift/saturation constants.

### FILE: `sources/desktop/qtbase/src/gui/painting/qimagescale_neon.cpp`
- **Purpose:** ARM NEON SIMD acceleration for the same mixed scaling kernels.
- **Important symbols/config:** `qt_qimageScaleAARGBA_*_neon<RGB>`, helper returning `uint32x4_t`.
- **Dependencies:** `qimagescale_p.h`, NEON intrinsics, guarded by `__ARM_NEON__`.
- **Integration role:** Runtime-selected fast path for ARM platforms.
- **Risks:** Lane packing/narrowing steps can introduce channel/order bugs; duplicated algorithm across backends can drift.
- **Study notes:** Confirm that `RGB=true` behavior (force alpha 0xff) matches non-alpha scaler semantics.

### FILE: `sources/desktop/qtbase/src/gui/painting/qimagescale_p.h`
- **Purpose:** Private header defining `QImageScaleInfo` and thread-splitting helper.
- **Important symbols/config:** `multithread_pixels_function` with `QT_CONFIG(qtgui_threadpool)`, `QGuiApplicationPrivate::qtGuiThreadPool()`, `QLatch`.
- **Dependencies:** Qt GUI private threadpool APIs, `QImage`.
- **Integration role:** Shared internal contract between scalar and SIMD scaling implementations.
- **Risks:** Threadpool availability/current-thread containment checks affect performance determinism.
- **Study notes:** Segment count heuristic is area-based (`(sh*sw)>>16`), capped by destination height.

### FILE: `sources/desktop/qtbase/src/gui/painting/qimagescale_sse4.cpp`
- **Purpose:** SSE4.1 SIMD acceleration for mixed scaling kernels.
- **Important symbols/config:** `qt_qimageScaleAARGBA_*_sse4<RGB>`, `_mm_cvtepu8_epi32` unpack strategy, explicit instantiations.
- **Dependencies:** `qdrawhelper_x86_p.h`, `qsimd_p.h`, `QT_COMPILER_SUPPORTS_SSE4_1`.
- **Integration role:** x86 fast path selected at runtime by `qCpuHasFeature(SSE4_1)`.
- **Risks:** Packed/narrowed conversions and right-shift constants are correctness-critical; code duplication with NEON/LSX increases divergence risk.
- **Study notes:** Useful baseline backend to compare against scalar for regressions because intrinsics map closely to scalar integer ops.

### FILE: `sources/desktop/qtbase/src/gui/painting/qmath_p.h`
- **Purpose:** Small private math helpers/constants for painting.
- **Important symbols/config:** `Q_PI`, `Q_MM_PER_INCH`, `qt_mapFillRect`.
- **Dependencies:** `QTransform`, `QRectF`, Qt fuzzy checks.
- **Integration role:** Utility for robust rectangle mapping under scale/90°-rotation transforms.
- **Risks:** Assumes restricted transform types (`<=TxScale` or orthogonal rotate); misuse outside assumptions may assert/fail.
- **Study notes:** Key detail is mapping corners directly to avoid rounding artifacts from mapped size arithmetic.

### FILE: `sources/desktop/qtbase/src/gui/painting/qmemrotate.cpp`
- **Purpose:** Generic memory/image rotation kernels (90/180/270) across pixel sizes.
- **Important symbols/config:** Tiled algorithms (`tileSize=32`), packed little-endian optimization for 8/16-bit-like types, `QT_IMPL_MEMROTATE` macro family, function table `qMemRotateFunctions`.
- **Dependencies:** `qmemrotate_p.h`, `qpixellayout_p.h`.
- **Integration role:** Low-level primitive reused by blur and other transpose/rotation operations in raster engine.
- **Risks:** Raw pointer arithmetic and packing assumptions are sensitive to alignment/endian/type-width; high blast radius if broken.
- **Study notes:** Distinguish packed vs unpacked paths and how BPP dispatch table maps format bit-depth to rotate entrypoints.

### FILE: `sources/desktop/qtbase/src/gui/painting/qmemrotate_p.h`
- **Purpose:** Private declarations for typed `qt_memrotate{90,180,270}` APIs.
- **Important symbols/config:** `QT_DECL_MEMROTATE(type)` macro declarations for `quint8/16/24/32/64`.
- **Dependencies:** Qt GUI private globals and drawhelper types (`quint24`).
- **Integration role:** Shared interface consumed by callers like blur/transposition code.
- **Risks:** Private API; signature drift can break multiple internal modules.
- **Study notes:** No logic here; treat as ABI contract internal to QtGui.

### FILE: `sources/desktop/qtbase/src/gui/painting/qoutlinemapper.cpp`
- **Purpose:** Converts `QPainterPath`/`QVectorPath` into FreeType-style `QT_FT_Outline` for rasterization.
- **Important symbols/config:** `QOutlineMapper::{convertPath,curveTo,endOutline,convertElements,clipElements}`, fixed conversion `qreal_to_fixed_26_6`, clip trigger logic.
- **Dependencies:** `QBezier`, `QPainterPath`, `QVectorPath`, transforms, raster coord limits from private headers.
- **Integration role:** Bridge from high-level path geometry to scan-converter input in raster paint engine.
- **Risks:** Recursive-style fallback in projective/clipped cases, precision loss in fixed-point conversion, clipping path intersection overhead.
- **Study notes:** Track lifecycle: `beginOutline` -> element accumulation/curve flattening -> transform -> optional clip -> FT buffer emission.

### FILE: `sources/desktop/qtbase/src/gui/painting/qoutlinemapper_p.h`
- **Purpose:** Private class definition for outline mapping state machine.
- **Important symbols/config:** `QT_RASTER_COORD_LIMIT`, buffers (`QDataBuffer` fields), `setMatrix` curve threshold scaling, subpath closing behavior.
- **Dependencies:** raster/private paint engine headers, FreeType-compatible outline structs.
- **Integration role:** Declares core internal geometry-to-outline conversion API used by rasterization.
- **Risks:** Public members (internal) expose mutable state; subtle invariants around `m_element_types` vs `m_elements`.
- **Study notes:** `setMatrix` computes flattening threshold inversely by transform scale for curve quality/perf balance.

### FILE: `sources/desktop/qtbase/src/gui/painting/qpagedpaintdevice.cpp`
- **Purpose:** Base implementation for paged output devices (`QPrinter`, `QPdfWriter`) delegating to private backend.
- **Important symbols/config:** ctor/dtor ownership of `QPagedPaintDevicePrivate`, forwarding setters (`setPageLayout/Size/Orientation/Margins`), page ranges accessors.
- **Dependencies:** `QPagedPaintDevicePrivate`, `QPageLayout`, `QPageRanges`.
- **Integration role:** Stable public API shell around backend-specific paging/printing behavior.
- **Risks:** Behavioral correctness depends on backend implementations; misuse timing around `newPage()` noted in docs.
- **Study notes:** Mostly delegation + documentation; no rendering logic.

### FILE: `sources/desktop/qtbase/src/gui/painting/qpagedpaintdevice.h`
- **Purpose:** Public abstract interface for multi-page paint devices.
- **Important symbols/config:** pure virtual `newPage()`, `PdfVersion` enum (must sync with PDF engine), page layout and range APIs.
- **Dependencies:** `QPaintDevice`, `QPageLayout`, `QPageRanges`.
- **Integration role:** Contract implemented by print/PDF devices.
- **Risks:** Enum synchronization requirement is a maintenance hazard.
- **Study notes:** Includes `#undef B0` guard to avoid macro conflicts with terminal headers.

### FILE: `sources/desktop/qtbase/src/gui/painting/qpagedpaintdevice_p.h`
- **Purpose:** Private backend interface for `QPagedPaintDevice`.
- **Important symbols/config:** pure virtual layout mutators/query, state fields `pageRanges`, `pageOrderAscending`, `printSelectionOnly`.
- **Dependencies:** public `QPagedPaintDevice`, Qt private global header.
- **Integration role:** Backend hook-point used by concrete printer/PDF internals.
- **Risks:** Extra state kept for legacy compatibility (`QTextDocument::print`) can constrain refactoring.
- **Study notes:** `get()` helper exposes private pointer from public device.

### FILE: `sources/desktop/qtbase/src/gui/painting/qpagelayout.cpp`
- **Purpose:** Implements `QPageLayout` behavior: units, margins, orientation, full/paint rect calculations, bounds policies.
- **Important symbols/config:** `qt_pointMultiplier`, `qt_convertMargins`, `QPageLayoutPrivate`, `Mode` (`Standard`/`FullPage`), `OutOfBoundsPolicy` (`Reject`/`Clamp` since 6.8).
- **Dependencies:** `QPageSize`, margin/unit math, pixel multiplier from page size module.
- **Integration role:** Core page geometry model used by printing and paged painting APIs.
- **Risks:** Rounding policy (ceil/round to 2 decimals) can cause subtle off-by-one pixel differences; orientation updates adjust max margins with derived deltas.
- **Study notes:** Important distinction: `isEquivalentTo()` compares physical equivalence, while `operator==` is strict attribute equality.

### FILE: `sources/desktop/qtbase/src/gui/painting/qpagelayout.h`
- **Purpose:** Public `QPageLayout` API declaration.
- **Important symbols/config:** enums `Unit`, `Orientation`, `Mode`, `OutOfBoundsPolicy`; getters/setters for size/orientation/margins/rects.
- **Dependencies:** `QPageSize`, `QMarginsF`, shared-data pointer semantics.
- **Integration role:** Front-door API for page geometry across Qt printing stack.
- **Risks:** Must stay unit-enum synchronized with related APIs (`QPageSize`, `QPrinter`).
- **Study notes:** Backward-compat overload guards for pre-6.8 margin setters.

### FILE: `sources/desktop/qtbase/src/gui/painting/qpageranges.cpp`
- **Purpose:** Implements page interval collection with parsing/serialization.
- **Important symbols/config:** `QPageRangesPrivate::mergeIntervals`, `addPage`, `addRange`, `fromString`, `toString`, `contains`, datastream/debug operators.
- **Dependencies:** `QStack`, `QList`, shared-data private class.
- **Integration role:** Used by `QPagedPaintDevice` and printing flows to represent selected pages.
- **Risks:** Parsing is strict (invalid token returns empty range set); warnings only for invalid programmatic adds.
- **Study notes:** Intervals are normalized and merged, including adjacency (`top.to < next.from - 1` split condition).

### FILE: `sources/desktop/qtbase/src/gui/painting/qpageranges.h`
- **Purpose:** Public value type for page ranges.
- **Important symbols/config:** nested `Range{from,to}`, comparison operators, move/shared semantics, parse/format API.
- **Dependencies:** Qt shared-data and metatype facilities.
- **Integration role:** UI/print settings serialization and transport type.
- **Risks:** `Range` defaults to `-1/-1`; callers should rely on API helpers instead of raw intervals unless validated.
- **Study notes:** Designed for cheap copy; explicit detach available.

### FILE: `sources/desktop/qtbase/src/gui/painting/qpageranges_p.h`
- **Purpose:** Private storage for page ranges.
- **Important symbols/config:** `QList<QPageRanges::Range> intervals`, `mergeIntervals()` declaration.
- **Dependencies:** private global headers.
- **Integration role:** Hidden backing store for implicitly-shared public `QPageRanges`.
- **Risks:** Minimal, but private ABI changes impact serialization behavior indirectly.
- **Study notes:** Logic lives in `.cpp`; this is structural only.

### FILE: `sources/desktop/qtbase/src/gui/painting/qpagesize.cpp`
- **Purpose:** Implements page size database and conversion/matching logic for standard/custom paper sizes.
- **Important symbols/config:** large `qt_pageSizes[]` table, Windows DMPAPER mappings/conversions, `QPageSizePrivate`, unit/pixel conversions, fuzzy matching (`tolerance=3pt`), key/name/id helpers.
- **Dependencies:** QtCore translation (`QCoreApplication::translate`), geometry classes, metatype, printing-related enums.
- **Integration role:** Canonical source of page-size metadata used by `QPageLayout`, printers, PDF output, and platform print plugins.
- **Risks:** Huge static table and alias mappings are maintenance-heavy; synchronization assertions with enum ordering are critical; fuzzy matching may select nearby standard unexpectedly.
- **Study notes:** Distinguish strict identity (`equals`) from physical equivalence (`isEquivalentTo` by point size). Watch conversions through points as canonical intermediary.

### FILE: `sources/desktop/qtbase/src/gui/painting/qpagesize.h`
- **Purpose:** Public API for page size identity, units, and conversions.
- **Important symbols/config:** `PageSizeId` enum (large, alias values), `Unit`, `SizeMatchPolicy`, constructors for standard/custom sizes.
- **Dependencies:** shared data, metatype, geometry forward declarations.
- **Integration role:** Primary type for selecting/reporting paper sizes across Qt.
- **Risks:** Enum-order coupling with `.cpp` tables and external APIs; macro conflict guard for `B0`.
- **Study notes:** `AnsiA/B`, `Envelope*` aliases preserve compatibility naming while mapping to existing IDs.

### FILE: `sources/desktop/qtbase/src/gui/painting/qpaintdevice.cpp`
- **Purpose:** Base `QPaintDevice` implementation for metric querying and lifecycle checks.
- **Important symbols/config:** `devicePixelRatio()` decoding via encoded metric pairs, `metric()` fallback behavior, `qt_paint_device_metric` export.
- **Dependencies:** subclass overrides of `metric()`, painter lifecycle (`painters` count).
- **Integration role:** Foundational abstraction used by all drawable devices in Qt.
- **Risks:** Legacy metric-encoding workaround is fragile; unimplemented metrics return defaults with warnings, which can mask subclass bugs.
- **Study notes:** DPR path prioritizes scaled integer metric, then falls back to decoded double metrics for fractional support.

