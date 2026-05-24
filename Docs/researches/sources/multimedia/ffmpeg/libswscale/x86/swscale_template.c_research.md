# Research: sources/multimedia/ffmpeg/libswscale/x86/swscale_template.c

Source group: `group-023625-cae2896f8719`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libswscale/x86/rgb2rgb.c`
- Purpose: x86-side RGB/YUV packing, unpacking, byte-shuffle, and planar/packed conversion primitives, mostly MMXEXT inline asm with scalar cleanup tails.
- Important symbols/config: large `DECLARE_ASM_CONST` mask/coefficient table; macros like `PREFETCH`, `MOVNTQ`, `SFENCE`, `EMMS`; init entrypoint `rgb2rgb_init_x86()` and MMXEXT binder `rgb2rgb_init_mmxext()`.
- Dependencies: `rgb2rgb.h` global function pointers, `swscale_internal.h`, x86 CPU feature helpers (`INLINE_*`, `EXTERNAL_*`), and external shuffle/uyvy routines.
- Integration role: installs fastest available converters (`rgb24tobgr32`, `yuyvtoyuv420`, `deinterleaveBytes`, `shuffle_bytes_*`, etc.) used by swscale pixel-format pipelines.
- Risks: width/alignment assumptions in comments and loops, MMX state handling correctness (`EMMS` required), 32-bit-only branches (`ARCH_X86_32`, `HAVE_7REGS`), and high maintenance cost from macro+asm mixing.
- Study notes: trace by family (RGB<->RGB, planar<->packed YUV, extract/deinterleave helpers) rather than function-by-function first.

## `sources/multimedia/ffmpeg/libswscale/x86/rgb_2_rgb.asm`
- Purpose: external SIMD implementations for 4-byte channel shuffle variants and `uyvy -> yuv422` extraction.
- Important symbols/config: `SHUFFLE_BYTES` macro generates `ff_shuffle_bytes_*_{ssse3,avx2,avx512icl}`; `UYVY_TO_YUV422` macro generates `ff_uyvytoyuv422_{sse2,avx,avx2,avx512icl}`.
- Dependencies: `x86util.asm` calling/macros, feature guards (`HAVE_AVX2_EXTERNAL`, `HAVE_AVX512ICL_EXTERNAL`), C prototypes in `rgb2rgb.c`.
- Integration role: selected at runtime in `rgb2rgb_init_x86()` via CPU flags.
- Risks: tail/mask logic complexity (especially AVX512 k-masks), and multiple ISA paths that must stay behaviorally identical.
- Study notes: verify generated symbol names match C extern declarations exactly.

## `sources/multimedia/ffmpeg/libswscale/x86/scale.asm`
- Purpose: macro-generated SSE2/SSSE3/SSE4 horizontal scaler kernels for many source bit-depths and filter sizes.
- Important symbols/config: `SCALE_FUNC`/`SCALE_FUNCS*` macros emit `hscale<from>to<15|19>_<4|8|X4|X8>_<opt>`; constants `max_19bit_int`, `minshort`, `unicoeff`.
- Dependencies: filter tables/positions from swscale core; `x86util.asm` SIMD abstractions.
- Integration role: bound in `ff_sws_init_swscale_x86()` as `hyScale`/`hcScale`.
- Risks: macro complexity, signed/unsigned conversion trick for 16-bit input (`psubw minshort` + compensation), and clipping differences between 15-bit and 19-bit intermediates.
- Study notes: start with fixed-size (4/8) paths, then `X4/X8` variable-filter paths.

## `sources/multimedia/ffmpeg/libswscale/x86/scale_avx2.asm`
- Purpose: AVX2 gather-based horizontal scaler specialization for `8bpc -> 15-bit` intermediate.
- Important symbols/config: emits `hscale8to15_4_avx2` and `hscale8to15_X4_avx2`; uses `vpgatherdd`, `swizzle`, `four`.
- Dependencies: AVX2/x86_64 only; selected from C when `EXTERNAL_AVX2_FAST` and not `AV_CPU_FLAG_SLOW_GATHER`.
- Integration role: optional fast path replacing SSE hscale for supported cases.
- Risks: gather performance is CPU-dependent; supports only subset (8-bit source, to15 path), so dispatch matrix is easy to misread.
- Study notes: compare with `scale.asm` for algorithm equivalence; this file is a targeted acceleration, not full replacement.

## `sources/multimedia/ffmpeg/libswscale/x86/swscale.c`
- Purpose: x86 swscale glue/dispatch plus MMX dither/filter-table preparation.
- Important symbols/config: `ff_updateMMXDitherTables()`, `ff_sws_init_range_convert_x86()`, `ff_sws_init_swscale_x86()`; macro families for declaring/assigning scale/input/range funcs.
- Dependencies: swscale internals (`SwsInternal`, filter arrays, pixel-format helpers), CPU flags, many external asm entrypoints.
- Integration role: central runtime selector wiring function pointers for horizontal/vertical scaling, colorspace conversion, packed/planar readers, and range conversion.
- Risks: very large conditional dispatch matrix (format x bpc x flags x ISA), subtle constraints (endianness, semiplanar, `SWS_ACCURATE_RND`, `SWS_FULL_CHR_H_INT`).
- Study notes: map dispatch in layers: range-convert, h/v scale, src read, dst write, full-chroma paths.

## `sources/multimedia/ffmpeg/libswscale/x86/swscale_template.c`
- Purpose: MMXEXT inline-asm template implementing yuv->packed conversions (`_X`, `_1`, `_2` variants, accurate/non-accurate paths).
- Important symbols/config: large asm string macros (`YSCALEYUV2PACKEDX*`, `YSCALEYUV2RGBX`, `WRITE*`) and `RENAME()` templating.
- Dependencies: included from `swscale.c` with compile-time defines; uses struct-offset macros/constants from `swscale_internal.h`.
- Integration role: provides legacy but still-used MMXEXT conversion kernels selected in x86 init.
- Risks: brittle macro/offset coupling, register-allocation fragility across 32/64-bit branches, difficult debugability.
- Study notes: follow one full path (e.g., `yuv2rgb32_X`) from UV/Luma accumulate to pack/store to understand shared macro building blocks.

## `sources/multimedia/ffmpeg/libswscale/x86/w64xmmtest.c`
- Purpose: Win64 ABI guard test for XMM clobbers around `sws_scale`.
- Important symbols/config: `wrap(sws_scale(...))` invoking `testxmmclobbers`.
- Dependencies: `libavutil/x86/w64xmmtest.h`, public `sws_scale`.
- Integration role: test harness, not runtime conversion logic.
- Risks: low; mainly ensures hand-written asm preserves required non-volatile XMM regs on Win64.
- Study notes: useful when introducing/updating x86 asm codepaths.

## `sources/multimedia/ffmpeg/libswscale/x86/yuv2rgb.c`
- Purpose: C wrappers/dispatch for SSSE3 YUV420(/YUVA420) to RGB/BGR/GBRP kernels.
- Important symbols/config: `YUV2RGB_LOOP` macro, per-format wrapper functions, `ff_yuv2rgb_init_x86()`.
- Dependencies: extern asm kernels from `yuv_2_rgb.asm`, dither tables (`ff_dither4/8`), CPU flags.
- Integration role: chooses and exposes `SwsFunc` for specific src/dst formats when SSSE3 is available.
- Risks: width rounding/tail handling via `h_size`, format constraints (mostly YUV420 family), alpha path conditional on `CONFIG_SWSCALE_ALPHA`.
- Study notes: this file is dispatch/orchestration; color math is in asm.

## `sources/multimedia/ffmpeg/libswscale/x86/yuv2yuvX.asm`
- Purpose: SIMD vertical combine+dither kernel (`ff_yuv2yuvX_*`) for producing 8-bit plane rows from filtered intermediates.
- Important symbols/config: `YUV2YUVX_FUNC` macro emits SSE2/SSE3/AVX2 variants; handles `offset` and unroll differences.
- Dependencies: filter-pointer table layout consumed from C wrapper calls in `swscale.c`; `x86util.asm`.
- Integration role: backend for `yuv2planeX` family selected by x86 init.
- Risks: pointer-walk contract is implicit (expects packed pointer+coeff structure), ISA-specific packing differences.
- Study notes: validate with corresponding C wrappers (`yuv2yuvX_sse2/sse3/avx2`) for remainder/alignment handling.

## `sources/multimedia/ffmpeg/libswscale/x86/yuv_2_rgb.asm`
- Purpose: SSSE3 pixel kernels converting YUV420/YUVA420 to RGB/BGR 15/16/24/32 and GBRP.
- Important symbols/config: macro `yuv2rgb_fn` generates concrete symbols (`ff_yuv_420_rgb24_ssse3`, etc.); uses coefficient/offset vectors from `SwsInternal` tables and format-specific pack/shuffle masks.
- Dependencies: called by wrappers in `yuv2rgb.c`; relies on `x86util.asm` macros and constant tables in `SECTION_RODATA`.
- Integration role: primary per-pixel SIMD math engine for those SSSE3 paths.
- Risks: many format-specific pack paths in one macro body, subtle channel-order handling (`rgb` vs `bgr` vs `gbrp`), alpha/bitdepth packing correctness sensitivity.
- Study notes: inspect one format at a time (e.g., RGB24) and then compare only the packing tail for other formats.

