# Research: sources/desktop/qtbase/src/gui/painting/qdrawingprimitive_sse2_p.h

Source group: `group-014370-6e42f1895b2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/painting/qdrawhelper_sse2.cpp`
- **Purpose:** SSE2-optimized raster composition, fill, blit, gradient fetch, and scaling paths for ARGB/RGB pixel formats.
- **Important symbols/config:**
  - `QT_COMPILER_SUPPORTS_SSE2`, `#ifndef QDRAWHELPER_AVX`, `#ifndef __haswell__`.
  - Blend/composition entry points: `qt_blend_argb32_on_argb32_sse2`, `qt_blend_rgb32_on_rgb32_sse2`, `comp_func_*_sse2`.
  - SIMD memfill helpers: `qt_memfillXX_aligned`, `qt_memfill32_sse2`, `qt_memfill64_sse2`.
  - Bitmap blit: `qt_bitmapblit{32,8888,16}_sse2`.
  - Gradient/scaling: `qt_fetch_radial_gradient_sse2`, `qt_scale_image_argb32_on_argb32_sse2`.
- **Dependencies:** `qdrawhelper_x86_p.h`, `qdrawingprimitive_sse2_p.h` macros, `qpaintengine_raster_p.h`, x86 intrinsics.
- **Integration role:** High-frequency backend in Qt raster paint engine; selected by CPU feature dispatch and used by blend/store/fetch pipelines.
- **Risks:** Alignment-sensitive `_mm_load_si128/_mm_store_si128`; many fast paths depend on exact alpha semantics and fixed-point rounding; boundary corrections in scaling are critical for OOB prevention.
- **Study notes:** Trace macro expansions (`BYTE_MUL_SSE2`, `BLEND_SOURCE_OVER_*`) first; then follow prologue/SIMD loop/epilogue structure reused across functions.

## FILE: `sources/desktop/qtbase/src/gui/painting/qdrawhelper_sse4.cpp`
- **Purpose:** SSE4.1 conversion/fetch/store routines for premultiplied/non-premultiplied ARGB/RGBA and RGBA64/RGBA32F formats.
- **Important symbols/config:**
  - `QT_COMPILER_SUPPORTS_SSE4_1`, `#ifndef __haswell__`, `QT_CONFIG(raster_64bit)`, `QT_CONFIG(raster_fp)`.
  - Core converters: `convertARGBToARGB32PM_sse4`, `convertARGBFromARGB32PM_sse4`, `convertARGBFromRGBA64PM_sse4`, `convertRGBA64FromRGBA64PM_sse4`.
  - Public hooks: `fetch*`, `store*`, `destStore*` functions.
  - `reciprocal_mul_ps` Newton-Raphson refinement for unpremultiply/division.
- **Dependencies:** `qdrawhelper_p.h`, `qdrawingprimitive_sse2_p.h` (`qUnpremultiply_sse4`, pixel-order helpers), `qpixellayout_p.h`, raster buffer APIs.
- **Integration role:** Pixel format conversion layer between internal PM buffers and external surface layouts.
- **Risks:** FP exception-mask dependent fallback path; precision/rounding differences between integer and float paths; assumptions on channel count/order must match layout tables.
- **Study notes:** Map each `store*/fetch*` wrapper to templated converter parameters (`RGBA`, `RGBx`, `mask`) to understand behavior quickly.

## FILE: `sources/desktop/qtbase/src/gui/painting/qdrawhelper_ssse3.cpp`
- **Purpose:** SSSE3-specific blend and 24-bit pixel utilities (fetch, fill, channel swap), with optimized misaligned-source handling.
- **Important symbols/config:**
  - `QT_COMPILER_SUPPORTS_SSSE3`.
  - `BLEND_SOURCE_OVER_ARGB32_SSSE3` and `BLENDING_LOOP` macro using `_mm_alignr_epi8`.
  - 24bpp helpers: `fetchPixelsBPP24_ssse3`, `qt_memfill24_ssse3`, `rbSwap_888_ssse3`.
- **Dependencies:** `qdrawhelper_x86_p.h`, `qdrawingprimitive_sse2_p.h`, external `qt_convert_rgb888_to_rgb32_ssse3`.
- **Integration role:** Specialized path for SSSE3-capable CPUs, mainly improving unaligned blend throughput and RGB888 handling.
- **Risks:** Macro-generated control flow is hard to audit; `_mm_maskmoveu_si128` and byte-shuffle logic are easy to break; in-place vs out-of-place swap paths differ.
- **Study notes:** Start with aligned case, then inspect `palignrOffset` switch (4/8/12) and fallback scalar tail.

## FILE: `sources/desktop/qtbase/src/gui/painting/qdrawhelper_x86_p.h`
- **Purpose:** Private declarations for x86 SIMD draw-helper entry points.
- **Important symbols/config:** `#ifdef __SSE2__` function declarations; `numCompositionFunctions = 38`.
- **Dependencies:** `qtguiglobal_p.h`, `qdrawhelper_p.h`.
- **Integration role:** Common interface header tying SIMD implementations to dispatch/registration code.
- **Risks:** Declaration/definition drift across SIMD files can silently break dispatch at link/runtime.
- **Study notes:** Use as index of x86-optimized public helper symbols.

## FILE: `sources/desktop/qtbase/src/gui/painting/qdrawingprimitive_lsx_p.h`
- **Purpose:** LoongArch LSX SIMD primitives mirroring SSE blend/interpolate/unpremultiply/color-conversion helpers.
- **Important symbols/config:**
  - Guarded by `__loongarch_sx`.
  - Core ops: `BYTE_MUL_LSX`, `INTERPOLATE_PIXEL_255_LSX`, `BLEND_SOURCE_OVER_ARGB32_LSX`, const-alpha variant.
  - Converters: `qUnpremultiply_lsx`, `qConvertArgb32ToA2rgb30_lsx`, `qConvertRgba64ToRgb32_lsx`.
- **Dependencies:** `qsimd_p.h`, `qdrawhelper_loongarch64_p.h`, `qrgba64_p.h`.
- **Integration role:** Architecture-parity backend enabling Qt raster codepaths on LoongArch with same compositing math contracts.
- **Risks:** Intrinsic semantics differ from SSE; manual mask/vector extraction and saturation steps are correctness-sensitive.
- **Study notes:** Compare one-by-one with SSE2 header equivalents to validate formula parity and edge-case handling.

## FILE: `sources/desktop/qtbase/src/gui/painting/qdrawingprimitive_sse2_p.h`
- **Purpose:** Core SSE2 pixel math macros/functions used by multiple x86 draw-helper implementations.
- **Important symbols/config:**
  - `BYTE_MUL_SSE2`, `INTERPOLATE_PIXEL_255_SSE2`.
  - Blend macros: `BLEND_SOURCE_OVER_ARGB32_SSE2`, const-alpha variant, helper macro.
  - SSE4-targeted inline utilities: `qUnpremultiply_sse4`, `qConvert*_*_sse4`.
- **Dependencies:** `qsimd_p.h`, `qdrawhelper_x86_p.h`, `qrgba64_p.h`, runtime blend helpers (`blend_pixel`, alignment macros).
- **Integration role:** Shared low-level math contract for SSE2/SSSE3/SSE4 paint paths.
- **Risks:** Macro side effects and hidden variable assumptions (`x`, `const_alpha`) can cause subtle misuse; portability constrained by instruction availability and compile targets.
- **Study notes:** Treat this file as the canonical math/packing reference for x86 SIMD blend behavior.

## FILE: `sources/desktop/qtbase/src/gui/painting/qemulationpaintengine.cpp`
- **Purpose:** Wrapper paint engine that emulates behavior (opaque background, gradient coordinate modes, texture DPR handling) on top of a real `QPaintEngineEx`.
- **Important symbols/config:**
  - `QEmulationPaintEngine` methods: `fill`, `stroke`, `drawTextItem`, `drawPixmap`, `drawTiledPixmap`.
  - `combineXForm()` for object/device-space gradient or texture transform adaptation.
  - `fillBGRect()` for opaque background emulation.
- **Dependencies:** private painter/text engine internals (`qpainter_p.h`, `qtextengine_p.h`), delegated `real_engine`.
- **Integration role:** Compatibility layer preserving expected QPainter semantics where backend engine may not natively emulate them.
- **Risks:** State mutation around `penChanged()` in `drawTextItem` must be exception-safe; transform composition order differs by gradient mode and can regress rendering.
- **Study notes:** Follow background-mode branches first; they explain most emulation behavior differences.

## FILE: `sources/desktop/qtbase/src/gui/painting/qemulationpaintengine_p.h`
- **Purpose:** Private class declaration for `QEmulationPaintEngine`.
- **Important symbols/config:** Overrides for paint operations/state notifications; `flags()` returns `IsEmulationEngine | DoNotEmulate`; `real_engine` pointer.
- **Dependencies:** `qpaintengineex_p.h`.
- **Integration role:** Type contract used by Qt painting stack to wrap/forward with selective emulation.
- **Risks:** Raw `real_engine` ownership/lifetime assumptions are external; mismatch can cause dangling calls.
- **Study notes:** Pair with `.cpp` to see which methods are pure pass-through vs behavior-altering.

## FILE: `sources/desktop/qtbase/src/gui/painting/qfixed_p.h`
- **Purpose:** Internal fixed-point (`26.6`) numeric type and related geometry helpers (`QFixedPoint`, `QFixedSize`).
- **Important symbols/config:**
  - `QFixed` constructors, arithmetic/comparison ops, rounding/floor/ceil.
  - Overflow helpers `qAddOverflow(QFixed,...)`, `qMulOverflow(QFixed,...)`.
  - `QFIXED_MAX`, conversions to/from `qreal`.
- **Dependencies:** QtCore numeric/debug/types (`qnumeric.h`, `qpoint.h`, `qsize.h`).
- **Integration role:** Deterministic subpixel math for text/layout/raster subsystems.
- **Risks:** Manual scaling/shifting and signed conversions can overflow for large intermediates; division-by-zero path saturates to `0x7FFFFFFF`.
- **Study notes:** Remember invariant: internal `val` stores units of `1/64`.

## FILE: `sources/desktop/qtbase/src/gui/painting/qgrayraster.c`
- **Purpose:** FreeType-derived grayscale scan-converter computing exact coverage spans for anti-aliased outline rasterization.
- **Important symbols/config:**
  - Core worker state: `TWorker`, cell lists (`TCell`), banding (`TBand`).
  - Pipeline: `gray_compute_cbox` → decomposition (`QT_FT_Outline_Decompose`) → edge rendering (`gray_render_line/conic/cubic`) → sweep (`gray_sweep`) → span callback.
  - Error/overflow handling via `setjmp/longjmp` and band subdivision (`ErrRaster_Memory_Overflow`).
  - Uses `PIXEL_BITS=8`, even-odd vs non-zero fill handling in `gray_hline`.
- **Dependencies:** `qrasterdefs_p.h`, `qgrayraster_p.h`, C runtime, FreeType-like outline/span types.
- **Integration role:** Core monochrome/AA glyph/path raster backend used by Qt’s software rendering/text stack.
- **Risks:** Complex pointer arithmetic and recursive subdivision sensitivity; malformed outlines and table bounds rely on many manual checks; longjmp flow complicates reasoning.
- **Study notes:** Understand cell accumulation (`cover` + `area`) and span emission; that is the algorithmic heart.

## FILE: `sources/desktop/qtbase/src/gui/painting/qgrayraster_p.h`
- **Purpose:** C header exposing gray raster function table and minimum pool sizing.
- **Important symbols/config:** `MINIMUM_POOL_SIZE 8192`; exported `qt_ft_grays_raster` (`QT_FT_Raster_Funcs`).
- **Dependencies:** `qrasterdefs_p.h`, C linkage guards.
- **Integration role:** Public-private bridge for registering/using the rasterizer implementation in Qt.
- **Risks:** Too-small pool leads to fallback/reallocation/error paths in implementation.
- **Study notes:** Keep in sync with `TWorker`/`TCell` memory assumptions in `qgrayraster.c`.

## FILE: `sources/desktop/qtbase/src/gui/painting/qicc.cpp`
- **Purpose:** ICC profile serializer/deserializer for `QColorSpace`, supporting matrix/TRC and element-list (LUT/mAB/mBA) transforms.
- **Important symbols/config:**
  - Validation: `isValidIccProfile`, tag/offset/size sanity checks, D50 illuminant enforcement.
  - Writing: `toIccProfile`, `writeColorTrc`, `writeMab`.
  - Parsing: `fromIccProfile`, `parseTRC`, `parseLutData`, `parseMabData`, `parseA2B`, `parseDesc`, `parseCicp`, `parseChad`.
  - ICC structures/tags (`ICCProfileHeader`, `TagTableEntry`, many tag payload structs).
  - Logging category `qt.gui.icc`.
- **Dependencies:** Qt core I/O/endian/containers, color internals (`qcolor*` private headers), `QColorSpacePrivate` model data.
- **Integration role:** Central interchange layer between Qt color-management model and binary ICC payloads (load/save, profile preservation, color transform setup).
- **Risks:** **High-security surface** (`Qt-Security score: critical reason: data-parser`): untrusted binary parsing, integer overflow/truncation, offset arithmetic, channel/count assumptions, malformed tag combinations.
- **Study notes:** Read parse path in order: header validation → tag index validation → model selection (matrix vs nLUT) → per-tag parse; this mirrors trust boundaries.

## FILE: `sources/desktop/qtbase/src/gui/painting/qicc_p.h`
- **Purpose:** Private API declaration for ICC conversion functions.
- **Important symbols/config:** `QIcc::fromIccProfile`, `QIcc::toIccProfile`.
- **Dependencies:** `QByteArray`, `QColorSpace` forward declaration, private global header.
- **Integration role:** Minimal interface consumed by QtGui color-space code.
- **Risks:** Small surface, but directly fronts complex parser/serializer in `qicc.cpp`.
- **Study notes:** Use this header as entry point map; all heavy behavior is in implementation.

