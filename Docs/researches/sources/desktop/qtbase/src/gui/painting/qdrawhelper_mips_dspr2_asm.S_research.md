# Research: sources/desktop/qtbase/src/gui/painting/qdrawhelper_mips_dspr2_asm.S

Source group: `group-014369-6f4706d6acc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/src/gui/painting/qdrawhelper_lsx.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qdrawhelper_lsx.cpp)
- **Purpose:** LoongArch LSX SIMD backend for raster painting hot paths: blend/composition ops, memfill, bitmap blits, gradient fetch, image scaling, and pixel-format conversion (ARGB32/RGBA8888/RGBA64/float).
- **Important symbols/config:** `QT_COMPILER_SUPPORTS_LSX`; LSX intrinsics (`__lsx_*`); macros like `BLEND_SOURCE_OVER_ARGB32_*`, `INTERPOLATE_PIXEL_255_LSX`, `BYTE_MUL_LSX`, `ALIGNMENT_PROLOGUE_16BYTES`, `SIMD_EPILOGUE`; SIMD adapter class `QSimdLsx`; many `QT_FASTCALL` entry points used by drawhelper dispatch.
- **Dependencies:** `qdrawhelper_loongarch64_p.h`, `qdrawingprimitive_lsx_p.h`, `qpaintengine_raster_p.h`, plus scalar/external fallbacks (`qt_blend_rgb32_on_rgb32`, `qt_scale_image_argb32_on_argb32`, `qt_convert_rgb888_to_rgb32_lsx`).
- **Integration role:** Architecture-specific implementation layer plugged into Qt raster engine operator/fetch/store tables; accelerates per-scanline and per-span operations while preserving scalar fallback paths.
- **Risks:** High complexity and many format/order variants (`RGBA`/`RGBx` template flags) increase correctness risk; careful alpha edge handling is critical; alignment/tail handling is manual in multiple places; scale path has boundary fixups that are subtle and easy to regress.
- **Study notes:** Verify registration points in drawhelper init, then cross-check each LSX entry against scalar equivalent with tests for alpha `{0,255}`, odd widths, unaligned buffers, and premultiplied/unpremultiplied roundtrips.

## [sources/desktop/qtbase/src/gui/painting/qdrawhelper_mips_dsp.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qdrawhelper_mips_dsp.cpp)
- **Purpose:** C++ glue layer for MIPS DSP/DSPR2 raster acceleration: dispatches to assembly for blend/composition/fetch/store and handles per-row setup/fallback logic.
- **Important symbols/config:** `QT_COMPILER_SUPPORTS_MIPS_DSP`, optional `__MIPS_DSPR2__`; wrappers like `qt_blend_*_mips_dsp`, `comp_func_*_mips_dsp`, `qt_destFetch/StoreARGB32_mips_dsp`, `qt_fetchUntransformed_*_mips_dsp`.
- **Dependencies:** `qdrawhelper_p.h`, `qdrawhelper_mips_dsp_p.h` (asm prototypes), `qpaintengine_raster_p.h`, and many `*_asm_*` routines in `.S` files.
- **Integration role:** Bridges Qt’s generic composition API to MIPS-specific assembly kernels and handles odd-pixel prologues before x2 assembly loops.
- **Risks:** Manual odd-length handling is repeated and brittle; one section in `qt_blend_argb32_on_argb32_mips_dsp` appears to use `h` where row width/length would be expected (worth validating against upstream intent).
- **Study notes:** Trace each wrapper’s length/alpha conventions into matching assembly signature; prioritize review of odd-length and const-alpha paths.

## [sources/desktop/qtbase/src/gui/painting/qdrawhelper_mips_dsp_asm.S](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qdrawhelper_mips_dsp_asm.S)
- **Purpose:** Hand-written MIPS DSP assembly kernels for core compositing, memfill, rgb16/argb32 blend, fetch/store, and format fetch conversions.
- **Important symbols/config:** Entry macros `LEAF_MIPS_DSP`, helper macros like `BYTE_MUL_x2`/`INTERPOLATE_PIXEL_255` (from included asm header), endian-conditional pack/load/store macros for RGB16 paths.
- **Dependencies:** `qt_mips_asm_dsp_p.h` macro definitions; C++ wrappers in `qdrawhelper_mips_dsp.cpp`.
- **Integration role:** Performance-critical implementation used by C++ wrappers to process two pixels per iteration (`*_x2`) and accelerate legacy MIPS raster pipelines.
- **Risks:** Assembly maintenance burden, heavy reliance on calling convention/register discipline, sensitive alignment/endianness behavior, and limited readability for correctness audits.
- **Study notes:** Review macro bodies in `qt_mips_asm_dsp_p.h` first; then validate one operator end-to-end (`SourceOver`) against scalar reference for bit-exactness.

## [sources/desktop/qtbase/src/gui/painting/qdrawhelper_mips_dsp_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qdrawhelper_mips_dsp_p.h)
- **Purpose:** Private interface header declaring MIPS DSP/DSPR2 C++ and asm entry points used by Qt drawhelper.
- **Important symbols/config:** `QT_COMPILER_SUPPORTS_MIPS_DSP`, `__MIPS_DSPR2__`, many `extern "C"` asm prototypes plus C++ wrapper declarations.
- **Dependencies:** `qdrawhelper_p.h` types (`Operator`, `QSpanData`, `QRasterBuffer`, composition signatures).
- **Integration role:** Contract layer between architecture-specific implementation files and common raster engine code.
- **Risks:** Large prototype list is easy to drift from `.S` symbol names/signatures; there are duplicate declarations (for some solid functions), which is harmless but increases maintenance noise.
- **Study notes:** Keep this header synchronized with both asm exports and registration code; consider grouping declarations by operation class to reduce mismatch risk.

## [sources/desktop/qtbase/src/gui/painting/qdrawhelper_mips_dspr2_asm.S](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qdrawhelper_mips_dspr2_asm.S)
- **Purpose:** DSPR2-specific assembly for RGB565→ARGB32 conversion and accelerated RGB16 blend with const alpha.
- **Important symbols/config:** `LEAF_MIPS_DSPR2`, endian-aware macros (`PACK`, `LDHI`, `LDLO`), heavy unrolling and alignment-specialized branches.
- **Dependencies:** `qt_mips_asm_dsp_p.h` macros; called from DSPR2 paths in C++ wrappers.
- **Integration role:** Optional faster path when DSPR2 is available, complementing generic MIPS DSP kernels.
- **Risks:** Complex unrolled loops and mixed aligned/unaligned branches are hard to verify; correctness depends on strict pointer/length assumptions.
- **Study notes:** Test matrix should include aligned/unaligned src/dst combinations and tiny tails (`len < 8`) for both little- and big-endian builds.

## [sources/desktop/qtbase/src/gui/painting/qdrawhelper_neon.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qdrawhelper_neon.cpp)
- **Purpose:** ARM NEON backend for Qt raster operations: memfill, blend/composition, RGB16 helpers, scaling/transform hooks, gradient SIMD adapter, and premultiply/unpremultiply conversions.
- **Important symbols/config:** `__ARM_NEON__`, optional `ENABLE_PIXMAN_DRAWHELPERS`, `Q_BYTE_ORDER == Q_LITTLE_ENDIAN`; helper math (`qvdiv_255_u16`, `qvbyte_mul_u16`, `qvsource_over_u16`), `QSimdNeon`, many `QT_FASTCALL` fetch/store/convert functions.
- **Dependencies:** `qdrawhelper_neon_p.h`, `qblendfunctions_p.h`, `qpixellayout_p.h`, `qpaintengine_raster_p.h`, optional pixman asm symbols, and some inline asm helpers in this file.
- **Integration role:** Main ARM SIMD implementation used by drawhelper dispatch tables; can defer to pixman or Qt scalar paths depending on build flags and parameters.
- **Risks:** Multiple backend variants (pixman vs local NEON) can diverge semantically; endian/lane-shuffle correctness is delicate; tail handling with temporary 8-pixel buffers must stay consistent.
- **Study notes:** Validate parity between pixman-enabled and pixman-disabled builds; pay special attention to RGBA/ARGB channel reorder and premultiply precision.

## [sources/desktop/qtbase/src/gui/painting/qdrawhelper_neon_asm.S](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qdrawhelper_neon_asm.S)
- **Purpose:** ARMv7 NEON assembly helpers for 8-pixel blend kernels and 16-bit rotation primitives.
- **Important symbols/config:** Built only with `ENABLE_PIXMAN_DRAWHELPERS`; functions `blend_8_pixels_argb32_on_rgb16_neon`, `blend_8_pixels_rgb16_on_rgb16_neon`, `qt_rotate90_16_neon`; ELF visibility annotations and GNU-stack note.
- **Dependencies:** Called from `qdrawhelper_neon.cpp`; assumes NEON-enabled ARM toolchain (`.fpu neon`, `.arch armv7a`).
- **Integration role:** Micro-kernels used in higher-level C++ loops for chunked blending and tiled rotation.
- **Risks:** ABI/register assumptions and inline prefetch tuning are architecture-specific; only rotation-90 helper appears here (270 built by traversal logic around this primitive).
- **Study notes:** Benchmark-sensitive code; verify for correctness first, then performance on target ARM cores with/without cache pressure.

## [sources/desktop/qtbase/src/gui/painting/qdrawhelper_neon_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qdrawhelper_neon_p.h)
- **Purpose:** Private declaration header for NEON-accelerated drawhelper entry points.
- **Important symbols/config:** Guarded by `__ARM_NEON__`; exposes blend/scale/transform/memrotate/fetch/store/composition functions consumed by common raster code.
- **Dependencies:** `qdrawhelper_p.h` for shared raster types and signatures.
- **Integration role:** Interface boundary for wiring NEON implementations into dispatch tables and operator structs.
- **Risks:** Prototype drift versus implementations is the main concern; wide surface area makes refactors error-prone.
- **Study notes:** Keep declaration ordering aligned with implementation groups to simplify audits.

## [sources/desktop/qtbase/src/gui/painting/qdrawhelper_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/gui/painting/qdrawhelper_p.h)
- **Purpose:** Central private raster-drawhelper contract: core types, function-pointer APIs, pixel math helpers, gradient/texture/span state, and generic utility routines.
- **Important symbols/config:** `DrawHelper`, `Operator`, `QSpanData`, fetch/store/composition typedefs, global dispatch tables (`qBlendFunctions`, `qScaleFunctions`, `qTransformFunctions`, `qDrawHelper`), pixel helpers (`BYTE_MUL`, `INTERPOLATE_PIXEL_*`, RGB16 conversion), gradient template fetch pipeline.
- **Dependencies:** QtGui/QtCore private headers, `qsimd_p.h`, pixel layout/raster defs; architecture backends include this header to implement the declared contracts.
- **Integration role:** The hub that all architecture-specific backends conform to; defines semantics and shared math used across scalar/SIMD paths.
- **Risks:** Very high coupling; subtle math helpers are correctness-critical across all backends; any signature or semantic change ripples across many architecture files.
- **Study notes:** Treat as canonical behavior spec for backend parity; when auditing backend bugs, first confirm expected behavior from helpers/macros in this header.

