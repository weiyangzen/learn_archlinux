# Research: sources/desktop/qtbase/src/gui/painting/qdrawhelper.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/gui/painting/qdrawhelper.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/gui/painting/qdrawhelper.cpp/chunk-a773d1690195-00001-of-00002_research.md` |
| 2 | 262144-307520 | `Docs/researches/chunks/sources/desktop/qtbase/src/gui/painting/qdrawhelper.cpp/chunk-a773d1690195-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a773d1690195-00001-of-00002`

## `sources/desktop/qtbase/src/gui/painting/qdrawhelper.cpp` (CHUNK `a773d1690195-00001-of-00002`, bytes `0-262144`)

### Purpose
This chunk implements most of Qt raster paint engine’s low-level pixel pipeline: fetch source pixels, fetch/store destination pixels, transform/sampling (nearest + bilinear), composition/blending, gradient fetchers, glyph alpha blits, rectangle fills, and format-specific dispatch.

### Important Symbols / Configuration
- `QPixelLayout::BPP`, `fetch1Pixel<>`, `fetch1PixelTable`: per-bit-depth single-pixel readers.
- `destFetchProc[]`, `destStoreProc[]` (+ `64`/`FP` variants): per-`QImage::Format` destination access and writeback dispatch.
- `TextureBlendType` (`BlendUntransformed`, `BlendTiled`, `BlendTransformed*`) and `getBlendType()`: texture sampling mode selection.
- `getSourceFetch*()` + `sourceFetch*` tables: chooses source fetch implementation by format and transform mode.
- `fetchTransformed*` / `fetchTransformedBilinear*`: core transformed sampling paths, with fixed-point fast path and perspective slow path.
- `Operator` + `getOperator()`: central runtime binding of source fetch, dest fetch/store, composition functions, and mode optimization.
- `qDrawHelper[]`: master per-target-format function table (color blend, bitmap blit, alphamap blit, alphargb blit, rectfill).
- Compile-time feature gates: `QT_CONFIG(raster_64bit)`, `QT_CONFIG(raster_fp)`, `QT_CONFIG(qtgui_threadpool)`, SIMD macros (`__SSE2__`, `__ARM_NEON__`, `QT_COMPILER_SUPPORTS_LSX`, etc.).

### Dependencies
- Qt internals: `qdrawhelper_p.h`, `qpixellayout_p.h`, `qpaintengine_raster_p.h`, `qpainter_p.h`, `qguiapplication_p.h`.
- Color pipeline: `QColorTransform*`, `QColorTrcLut`, `QColorSpace`.
- CPU-specific helper headers: x86/SSE, NEON, LSX, MIPS DSP.
- Optional threading: `QThreadPool`, `QLatch` via `QT_THREAD_PARALLEL_FILLS`.

### Integration Role
- Serves as the shared execution backend for span-based rasterization (`qBlendTexture`, `qBlendGradient`, solid fills, glyph masks).
- Connects generic raster engine logic to format-specific and CPU-specific fast paths via function-pointer tables.
- Handles 32-bit, 64-bit, and float pipelines in parallel feature tracks.

### Risks / Hotspots
- Very high dispatch complexity; easy to introduce format/alpha-premultiplication mismatches.
- Many fast/slow and SIMD/scalar bifurcations; correctness drift risk between paths.
- Fixed-point transform math (`fixed_scale`, bounds checks, overflow guard via `canUseFastMatrixPath`) is sensitive.
- Threaded span execution assumes safe span partitioning; overlapping writes would be unsafe.
- Gamma-correct text blending paths are nuanced and include fallback behavior for invalid/non-opaque destination states.

### Study Notes
- Trace flow from `getOperator()` → `handleSpans<>` to understand how fetch/compose/store gets bound.
- Use `qDrawHelper[]` and `processTextureSpans*` tables as the primary map of format behavior.
- Compare ARGB32 specialized paths vs generic paths to see where performance-critical shortcuts exist.
- This chunk ends mid-initialization (`qInitDrawhelperFunctions`), so SIMD function-table overrides are only partially visible here.

### Chunk 2: `chunk-a773d1690195-00002-of-00002`

## `sources/desktop/qtbase/src/gui/painting/qdrawhelper.cpp` (chunk `a773d1690195-00002-of-00002`)

### Purpose
This chunk is the CPU-optimized dispatch initializer for Qt raster painting. It wires architecture-specific routines into global function-pointer tables used by blending, composition, fetch/convert/store, scaling, transforms, and gradient sampling.

### Important symbols and configuration
- Runtime feature gates: `qCpuHasFeature(SSSE3)`, `SSE4_1`, `ArchHaswell` (AVX2), `LSX`, `LASX`.
- Compile-time gates: `QT_COMPILER_SUPPORTS_*`, `__ARM_NEON__`, `__MIPS_DSP__`, `__MIPS_DSPR2__`, `QT_CONFIG(raster_64bit)`, `QT_CONFIG(raster_fp)`, `Q_BYTE_ORDER`, `ENABLE_PIXMAN_DRAWHELPERS`.
- Core dispatch tables being patched:
  - `qBlendFunctions`, `qScaleFunctions`, `qTransformFunctions`
  - `qt_functionForMode_C` / `qt_functionForModeSolid_C` (+ 64-bit/FP variants)
  - `qPixelLayouts[...]` hooks (`fetchTo*`, `convertTo*`, `storeFrom*`, `rbSwap`)
  - `qStoreFromRGBA64PM`, `qFetchToRGBA32F`, `qStoreFromRGBA32F`
  - `destFetchProc`, `destStoreProc`, `destStoreProc64`
  - `sourceFetchUntransformed`, `bilinearFastTransformHelperARGB32PM`
- End-of-file initializer hook: `Q_CONSTRUCTOR_FUNCTION(qInitDrawhelperFunctions);`.

### Dependencies
- Depends on many externally-defined SIMD/ASM entry points (`*_sse4`, `*_avx2`, `*_lsx`, `*_lasx`, `*_neon`, `*_mips_dsp`).
- Strongly coupled to `QImage::Format` and `QPainter::CompositionMode` enum indexing.
- Uses Qt raster types (`QRgba64`, `QRgbaFloat32`, `QRasterBuffer`, `QTextureData`, `QSpanData`, `QList<QRgb>`, `QDitherInfo`).

### Integration role
- Acts as the final binding layer between generic raster pipeline logic and platform-specialized implementations.
- Late assignments override earlier defaults, so the best available backend for current CPU/ABI is selected at startup.
- Ensures the object file triggers setup even if nothing references the init symbol directly.

### Risks
- Assignment order matters: later feature blocks can overwrite earlier function pointers.
- Conditional paths are fragmented across many macros; unsupported build/runtime combos can silently fall back.
- Endianness-specific NEON wiring (`Q_BYTE_ORDER == Q_LITTLE_ENDIAN`) can cause format mismatches if assumptions break.
- `#ifndef __haswell__` around some SSE4 mappings suggests subtle perf/correctness tuning differences by target.
- Any ABI/signature drift between extern declarations and implementations would be catastrophic at runtime.

### Study notes
- This is a partial view: it shows optimization override logic, not baseline/default table setup.
- For deeper understanding, trace where each dispatch array is declared and initialized before these overrides.
- Validate per-architecture behavior by checking which formats/composition modes get explicit optimized handlers versus implicit fallback.
