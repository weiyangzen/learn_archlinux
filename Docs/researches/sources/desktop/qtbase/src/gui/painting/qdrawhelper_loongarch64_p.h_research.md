# Research: sources/desktop/qtbase/src/gui/painting/qdrawhelper_loongarch64_p.h

Source group: `group-014368-2b8aae603bd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/painting/qcoregraphics.mm`
- **Purpose:** Apple-platform bridge between Qt raster/image types (`QImage`, `QPixmap`, `QIcon`, `QColor`, `QBrush`) and CoreGraphics/AppKit/UIKit objects (`CGImageRef`, `CGContextRef`, `NSImage`, `UIImage`, `CGColorRef`, `NSColor`).
- **Important symbols/config:**
  - `qt_mac_cgImageFormatForImage()` maps `QPixelFormat` to `vImage_CGImageFormat` + `CGBitmapInfo`.
  - `qt_mac_toCGImage()`, `qt_mac_toQImage(CGImageRef)`, `qt_mac_imageFormatForCGImage()` implement bidirectional conversion with format probing and fallback.
  - `NSImage (QtExtras)` category creates `NSImage` from `QImage`/`QIcon`, including DPR-aware representation sizing.
  - `QMacCGContext` wraps `CGBitmapContextCreate` or native paint-engine handles and applies clip/transforms.
  - Compile gates: `Q_OS_MACOS`, `QT_PLATFORM_UIKIT`.
- **Dependencies:** CoreGraphics, Accelerate/vImage, AppKit/UIKit, Qt private painting internals (`QPaintEnginePrivate`, `QIconPrivate`, `QPlatformPixmap`).
- **Integration role:** Core adapter used by Qt GUI painting and icon/image interop on macOS/iOS; mediates color space, premultiplication, byte order, and coordinate-system differences.
- **Risks/edge cases:**
  - Unsupported color models/bit layouts return invalid and trigger ARGB32 fallback.
  - Assertions/warnings on unsupported NSColor/CGColor models and pattern/system colors.
  - Complex CTM/clip/devicePixelRatio handling can cause subtle rendering offsets.
  - Uses private icon engine hook (`PlatformIconHook`) and class-name checks for NSColor subclasses (brittle across OS changes).
- **Study notes:** Track conversion fallbacks and ICC profile propagation; verify where callers depend on fast path vs fallback and how often unsupported formats occur.

## FILE: `sources/desktop/qtbase/src/gui/painting/qcoregraphics_p.h`
- **Purpose:** Private declarations for the CoreGraphics bridge APIs and `QMacCGContext`.
- **Important symbols/config:** declarations for image/color/brush conversion, clipping helper, `NSImage (QtExtras)` category (Objective‑C only), and `QMacCGContext`.
- **Dependencies:** Qt private mac header, CoreGraphics, optional AppKit/UIKit forward declarations.
- **Integration role:** Internal contract consumed by macOS/iOS painting code; not public API.
- **Risks:** Objective‑C/C++ boundary fragility (mangling macros for category methods), private header churn across Qt versions.
- **Study notes:** Treat as unstable internal ABI; check all call sites when signatures or platform guards change.

## FILE: `sources/desktop/qtbase/src/gui/painting/qcosmeticstroker.cpp`
- **Purpose:** Software rasterizer for cosmetic pen strokes (1‑pixel-ish lines) with aliased/AA and dashed support.
- **Important symbols/config:**
  - `QCosmeticStroker::setup()` selects stroke backend (`drawLine`/`drawLineAA`) and fast path (`FastDraw`) based on paint state and format.
  - `Dasher`/`NoDasher` manage dash pattern stepping in fixed-point units.
  - `clipLine()` performs floating-point clipping against expanded device bounds.
  - `drawPath()`, `drawLine()`, `drawPoints()` drive path decomposition and cap/dropout logic.
  - Fixed-point math: 26.6 (`toF26Dot6`) + `FDot16` increments.
- **Dependencies:** Raster paint engine state (`QRasterPaintEngineState`), span blending callbacks (`QSpanData`), `QVectorPath`, drawhelper macros.
- **Integration role:** Core path stroking path in Qt raster engine for cosmetic pens, including fast ARGB32 blend shortcuts.
- **Risks/edge cases:**
  - Dropout-control logic is intricate (`lastPixel`, `lastDir`, axis-aligned checks) and easy to regress.
  - Manual `malloc/free` for dash arrays; pattern size capped but still sensitive to malformed dash data.
  - Non-finite coordinates are silently clipped away.
  - Precision/rounding differences between aliased and AA paths may produce visible seams.
- **Study notes:** Focus on cap adjustment + dropout rules at joins and closed contours; compare fast path output against generic blend path.

## FILE: `sources/desktop/qtbase/src/gui/painting/qcosmeticstroker_p.h`
- **Purpose:** Private class definition for `QCosmeticStroker`.
- **Important symbols/config:** state fields for clipping, dash patterns, span buffer (`NSPANS=255`), fast-draw caches (`pixels`, `ppl`, `color`), direction enums for dropout control.
- **Dependencies:** raster paint engine private headers, vector path, drawhelper internals.
- **Integration role:** Data/control container used by `qcosmeticstroker.cpp` stroke templates.
- **Risks:** raw pointers and mutable shared paint-state assumptions; no copy/move semantics explicit but class is stateful and non-thread-safe.
- **Study notes:** Map each member to where it is mutated in `setup()/draw*()` to understand correctness invariants.

## FILE: `sources/desktop/qtbase/src/gui/painting/qcssutil.cpp`
- **Purpose:** Implements CSS-like border drawing utilities for Qt stylesheets (edges, rounded corners, special border styles).
- **Important symbols/config:**
  - `qDrawEdge()`, `qDrawRoundedCorners()`, `qDrawBorder()`.
  - `qNormalizeRadii()` clamps corner radii to rectangle constraints.
  - `paintsOver()` decides overlap precedence between adjacent edges.
  - Conditional compile under `QT_NO_CSSPARSER`.
- **Dependencies:** `QCss` parser enums/types, `QPainter`, Qt math helpers.
- **Integration role:** Rendering backend for stylesheet border visuals (solid/dashed/double/ridge/groove/inset/outset) including corner arcs/trapezoids.
- **Risks/edge cases:**
  - Recursive decomposition for double/ridge/groove styles can accumulate rounding artifacts.
  - Radii normalization is coarse (zeroes conflicting radii), potentially diverging from CSS browser behavior.
  - Off-by-one behavior depends on pen cap and integer rounding.
- **Study notes:** Validate style parity against expected CSS output, especially mixed border widths/colors + rounded corners.

## FILE: `sources/desktop/qtbase/src/gui/painting/qcssutil_p.h`
- **Purpose:** Private declarations for CSS border helper functions.
- **Important symbols/config:** exported prototypes for `qDrawBorder` and `qNormalizeRadii`; internal prototypes for edge/corner helpers.
- **Dependencies:** `qcssparser_p.h`, `QSize`, forward-declared `QPainter`.
- **Integration role:** Internal header shared by stylesheet/style rendering code.
- **Risks:** Private API instability; compile-time dependence on CSS parser feature flag.
- **Study notes:** Use as entry map for tracing stylesheet border paint call chain.

## FILE: `sources/desktop/qtbase/src/gui/painting/qdatabuffer_p.h`
- **Purpose:** Lightweight private dynamic buffer template for trivial element types.
- **Important symbols/config:**
  - `QDataBuffer<Type>` with manual capacity management (`reserve`, `resize`, `shrink`, `swap`).
  - Allocation via `QtPrivate::fittedMalloc/fittedRealloc` and `sizedFree`.
  - `Q_DISABLE_COPY_MOVE`; append via `add` / `operator<<`.
- **Dependencies:** Qt allocation utilities, `QTypeInfo`, `qSwap`, assertions.
- **Integration role:** Internal utility used where QVector-like behavior is needed with tight control and POD assumptions.
- **Risks/edge cases:**
  - Assumes non-complex `Type` (compile-time static assert in destructor).
  - No element construction/destruction semantics beyond raw assignment.
  - Capacity doubling may stress memory for large growth patterns.
- **Study notes:** Prefer only for trivially copyable data paths; verify callers never store complex RAII objects.

## FILE: `sources/desktop/qtbase/src/gui/painting/qdrawhelper_avx2.cpp`
- **Purpose:** AVX2-optimized raster operations for x86: composition, fills, pixel conversion, and bilinear fetch/scaling helpers.
- **Important symbols/config:**
  - Core SIMD math helpers: `BYTE_MUL_AVX2`, `INTERPOLATE_PIXEL_255_AVX2`, RGB64 variants.
  - Blend/composition kernels: `BLEND_SOURCE_OVER_*`, `comp_func_*_avx2`.
  - Memory fill kernels: `qt_memfill32_avx2`, `qt_memfill64_avx2`.
  - Texture sampling: `fetchTransformedBilinear*_*_avx2`, `intermediate_adder_avx2`.
  - Format conversion/fetch/store families (`ARGB32PM`, `RGBA64PM`, half-float/float paths).
  - Compile gates: `QT_COMPILER_SUPPORTS_AVX2`, `QT_CONFIG(raster_64bit)`, `QT_CONFIG(raster_fp)`.
- **Dependencies:** Qt drawhelper internals, x86 intrinsics, pixel layout/rgba helpers, alignment/prologue macros.
- **Integration role:** High-performance backend selected at runtime for AVX2-capable CPUs by drawhelper dispatch tables.
- **Risks/edge cases:**
  - Alignment/prologue/epilogue mask logic is correctness-critical.
  - Precision and rounding differ by path (8-bit/16-bit/fp), can affect visual diffs.
  - Architecture/compiler-specific workarounds (e.g., GCC bug handling) increase maintenance burden.
- **Study notes:** Compare with scalar/SSE2 equivalents when debugging; validate masked tail handling and premultiplied-alpha conversions first.

## FILE: `sources/desktop/qtbase/src/gui/painting/qdrawhelper_lasx.cpp`
- **Purpose:** LASX (LoongArch SIMD) backend mirroring drawhelper acceleration features for LoongArch64.
- **Important symbols/config:**
  - LASX equivalents of byte multiply/interpolation/blend/memfill and composition kernels (`*_lasx`).
  - Bilinear fetch helpers and intermediate buffer adder (`*_helper_lasx`, `intermediate_adder_lasx`).
  - Pixel conversion pipelines (`convertARGB*`, `fetchARGB*`, `fetchRGBA*`).
  - Helper shims for 128/256 register conversion (`lasx_set_q`, `lasx_extracti128_*`) and inline asm register handling.
  - Compile gate: `QT_COMPILER_SUPPORTS_LASX`.
- **Dependencies:** LoongArch intrinsics/asm conventions, `qdrawhelper_loongarch64_p.h`, shared drawhelper macros/data structures.
- **Integration role:** Architecture-specific acceleration path analogous to AVX2 on supported Loongson CPUs.
- **Risks/edge cases:**
  - Inline asm register-mapping logic is compiler-sensitive (clang/gcc differences handled via macros).
  - Tail-mask and boundary logic must stay behaviorally aligned with other SIMD backends.
  - Newer backend (2024) may have lower field maturity and less broad test coverage.
- **Study notes:** Cross-check against AVX2 algorithm structure; prioritize parity tests for alpha blending and bilinear sampling boundaries.

## FILE: `sources/desktop/qtbase/src/gui/painting/qdrawhelper_loongarch64_p.h`
- **Purpose:** Private declarations for LoongArch LSX/LASX drawhelper entry points.
- **Important symbols/config:** function prototypes for memfill, bitmap blits, ARGB/RGB blend kernels under `QT_COMPILER_SUPPORTS_LSX`/`QT_COMPILER_SUPPORTS_LASX`.
- **Dependencies:** `qdrawhelper_p.h`, Qt GUI private globals.
- **Integration role:** Interface layer for loongarch64 dispatch/registration code to call optimized implementations.
- **Risks:** Declaration/definition drift between LSX and LASX source files can break dispatch at build/link time.
- **Study notes:** Good starting file to enumerate loongarch64-optimized symbols and confirm coverage parity with other architectures.

