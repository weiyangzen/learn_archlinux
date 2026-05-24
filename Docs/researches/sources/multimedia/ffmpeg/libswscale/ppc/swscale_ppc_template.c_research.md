# Research: sources/multimedia/ffmpeg/libswscale/ppc/swscale_ppc_template.c

Source group: `group-023620-9bd46c020df8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libswscale/ppc/Makefile`
- **Purpose:** Registers PPC-specific `libswscale` objects for build/link.
- **Important symbols/config:** `OBJS += ppc/swscale_altivec.o ppc/yuv2rgb_altivec.o ppc/yuv2yuv_altivec.o ppc/swscale_vsx.o`.
- **Dependencies:** Build-time feature gating is inside each C file (`HAVE_ALTIVEC`, `HAVE_VSX`, endianness), not in this Makefile snippet.
- **Integration role:** Ensures PPC SIMD backends are compiled so runtime init (`ff_sws_init_swscale_ppc`, `ff_sws_init_swscale_vsx`, etc.) can install accelerated function pointers.
- **Risks:** Object inclusion without matching compiler flags/CPU intrinsics support can cause build portability issues; runtime guards prevent illegal execution but not compile-time misconfiguration.
- **Study notes:** This is the entry point for “backend is present in binary”; runtime CPU checks decide actual use.

## `sources/multimedia/ffmpeg/libswscale/ppc/swscale_altivec.c`
- **Purpose:** AltiVec backend for core swscale plane conversion paths and float grayscale output; also PPC init hook.
- **Important symbols/config:**  
  - Macro-driven include of `swscale_ppc_template.c` with `FUNC(name) name##_altivec` (big-endian AltiVec path).  
  - `yuv2plane1_float*_altivec` and scalar tails (`*_u`) for `GRAYF32{BE,LE}`.  
  - `ff_sws_init_swscale_ppc(SwsInternal *c)` assigns function pointers based on format/flags/CPU.
- **Dependencies:** `swscale_internal.h` (`SwsInternal` function pointers, format helpers), `av_get_cpu_flags`, `AV_CPU_FLAG_ALTIVEC`, `util_altivec.h`, `ff_yuv2*_*_altivec` from `yuv2rgb_altivec.c`, and chained `ff_sws_init_swscale_vsx(c)`.
- **Integration role:** First-stage PPC init for AltiVec, then delegates to VSX init so newer SIMD can override/extend behavior.
- **Risks:**  
  - Heavy conditional compilation (`HAVE_BIGENDIAN` blocks) means behavior differs sharply by platform.  
  - Float byte-swap vector logic is correctness-sensitive.  
  - Function selection depends on many flags (`SWS_BITEXACT`, `SWS_FULL_CHR_H_INT`, alpha needs), easy to regress if formats are added.
- **Study notes:** Focus on function-pointer assignment matrix and ordering (AltiVec init before VSX init).

## `sources/multimedia/ffmpeg/libswscale/ppc/swscale_ppc_template.c`
- **Purpose:** Shared template implementing vectorized horizontal scaling and plane conversion, specialized by macro definitions from includers (`altivec`/`vsx`).
- **Important symbols/config:**  
  - `FUNC(yuv2planeX_8_16)`, `FUNC(yuv2planeX)`, `FUNC(hScale_real)`.  
  - Scalar fallbacks: `yuv2planeX_u`, default branch in `hScale_real` for unsupported filter sizes.  
  - Relies on includer-defined macros like `LOAD_FILTER`, `LOAD_SRCV8`, `GET_VF4`, `VEC_ST`, `vzero`.
- **Dependencies:** Included directly (not standalone compilation unit) by PPC backend files; uses `SwsInternal`, `FFMIN`, clipping helpers, aligned local buffers.
- **Integration role:** Central reuse point to keep AltiVec/VSX algorithm structure consistent while swapping load/permute intrinsics per ISA/endianness.
- **Risks:**  
  - Template macro contract is implicit; missing/incorrect macro definitions in includer can silently miscompile.  
  - Multiple fast paths by `filterSize` (4/8/16) increase edge-case complexity.
- **Study notes:** Read alongside each includer’s macro block; template alone is incomplete by design.

## `sources/multimedia/ffmpeg/libswscale/ppc/swscale_vsx.c`
- **Purpose:** VSX-accelerated scaling and YUV conversion backend, including high-bit-depth plane paths and packed RGB/YUV outputs.
- **Important symbols/config:**  
  - Non-BE template include (`FUNC(name) name##_vsx`) for shared plane/hscale ops.  
  - Plane writers: `yuv2plane1_8_vsx`, `yuv2plane1_nbps_vsx`, `yuv2planeX_nbps_vsx`, `yuv2plane1_16_vsx`, `yuv2planeX_16_vsx` (Power8-gated).  
  - Packed converters via wrapper macros (`YUV2RGBWRAPPER*`, `YUV2PACKEDWRAPPER*`) for RGB24/BGR24/BGRA/RGBA/ARGB/ABGR and YUYV/YVYU/UYVY.  
  - Fast horizontal scalers: `hyscale_fast_vsx`, `hcscale_fast_vsx`; high-depth scalers: `hScale16To19_vsx`, `hScale16To15_vsx`.  
  - Init dispatcher `ff_sws_init_swscale_vsx`.
- **Dependencies:** CPU feature checks (`AV_CPU_FLAG_VSX`, `AV_CPU_FLAG_POWER8`), pixel-format helpers and descriptors, swscale flags (`SWS_FAST_BILINEAR`, `SWS_BITEXACT`, `SWS_FULL_CHR_H_INT`), `MAX_FILTER_SIZE`, PPC vector intrinsics.
- **Integration role:** Main PPC fast path on little-endian VSX systems; conditionally installs many `SwsInternal` callback pointers based on bit depth, format, and flags.
- **Risks:**  
  - Very high branching surface in init logic; format/flag combinations may leave gaps.  
  - Endianness split (`#if !HAVE_BIGENDIAN`) excludes major code paths on BE.  
  - Precision/rounding differences across `full` vs non-`full` chroma paths can produce subtle output deltas.
- **Study notes:** Build a decision table from `ff_sws_init_swscale_vsx` (inputs: cpu flags, dst format, dst bpc, options flags, alpha).

## `sources/multimedia/ffmpeg/libswscale/ppc/yuv2rgb_altivec.c`
- **Purpose:** AltiVec YUV→RGB conversion support, coefficient setup, and Altivec-specific packed-X conversion helpers.
- **Important symbols/config:**  
  - `SwsInternalAltivec` extension stores pre-splatted conversion coefficients and vertical filter banks.  
  - Core math helper `cvtyuvtoRGB`.  
  - `DEFCSP420_CVT` macro family creates converters for ABGR/BGRA/RGBA/ARGB/RGB24/BGR24 (currently disabled in runtime selector for known breakage).  
  - Active path: `altivec_uyvy_rgb32` and packed-X wrappers `ff_yuv2{abgr,bgra,argb,rgba,rgb24,bgr24}_X_altivec`.  
  - Init/setup APIs: `ff_yuv2rgb_init_ppc`, `ff_yuv2rgb_init_tables_ppc`, `ff_sws_init_altivec_bufs`, `ff_sws_free_altivec_bufs`.
- **Dependencies:** `SwsInternal` layout contract (`SWSINTERNAL_ADDITIONAL_ASM_SIZE` assertion), libavutil alloc/log/cpu/pixdesc helpers, `yuv2rgb_altivec.h`.
- **Integration role:** Supplies AltiVec RGB conversion hooks and precomputed vector coefficient storage used by `yuv2packedX_altivec`.
- **Risks:**  
  - Explicitly documented known-broken accelerated YUV420→RGB paths are compile-present but runtime-disabled (`#if 0` block).  
  - Width/alignment assumptions (e.g., multiples of 16) and manual tail handling via scratch buffer are fragile areas.  
  - Any `SwsInternal` size/layout change can break the extension contract.
- **Study notes:** Distinguish legacy direct converters (mostly disabled) from currently used packed-X path and table initialization.

## `sources/multimedia/ffmpeg/libswscale/ppc/yuv2rgb_altivec.h`
- **Purpose:** Declares AltiVec packed-X YUV→RGB entry points used by swscale PPC init code.
- **Important symbols/config:** `YUV2PACKEDX_HEADER(suffix)` macro emits six function prototypes for `{abgr,bgra,argb,rgba,rgb24,bgr24}`.
- **Dependencies:** `swscale_internal.h` for `SwsInternal`, standard integer types.
- **Integration role:** Interface boundary between `swscale_altivec.c`/`swscale_vsx.c` init dispatch and implementation in `yuv2rgb_altivec.c`.
- **Risks:** Prototype drift if wrapper signatures change in implementation.
- **Study notes:** Thin header; mainly a contract file.

## `sources/multimedia/ffmpeg/libswscale/ppc/yuv2yuv_altivec.c`
- **Purpose:** AltiVec-optimized unscaled planar YUV420 (`YV12` layout usage) to packed 4:2:2 (`YUYV422`/`UYVY422`) conversion.
- **Important symbols/config:**  
  - `yv12toyuy2_unscaled_altivec` and `yv12touyvy_unscaled_altivec`.  
  - Runtime hookup in `ff_get_unscaled_swscale_ppc`: requires AltiVec CPU, width multiple of 16, non-`SWS_BITEXACT`, source `AV_PIX_FMT_YUV420P`.
- **Dependencies:** swscale context/format fields, `AV_CPU_FLAG_ALTIVEC`, vector intrinsics from `util_altivec.h`.
- **Integration role:** Specialized fast path for unscaled conversion via `c->convert_unscaled`.
- **Risks:**  
  - Strong assumptions (alignment/stride/width comments) may be violated by atypical callers.  
  - Limited format coverage by design; other cases silently fall back elsewhere.  
  - Tail processing relies on vector loads near row end.
- **Study notes:** Good example of “fast unscaled path install” separate from general rescaling pipeline.

