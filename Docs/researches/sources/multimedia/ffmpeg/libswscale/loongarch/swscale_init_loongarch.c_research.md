# Research: sources/multimedia/ffmpeg/libswscale/loongarch/swscale_init_loongarch.c

Source group: `group-023619-2389ded278b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libswscale/loongarch/swscale.S`

- **Purpose:** LSX/LASX-targeted LoongArch assembly fast paths for horizontal scaling (`hscale`) and JPEG/full-range conversion helpers used by `libswscale`.
- **Important symbols/configuration:**  
  `ff_hscale_8_to_15_lsx`, `ff_hscale_8_to_19_lsx`, `ff_hscale_16_to_15_sub_lsx`, `ff_hscale_16_to_19_sub_lsx`; range converters `lumRange{From,To}Jpeg_{lsx,lasx}`, `chrRange{From,To}Jpeg_{lsx,lasx}`.  
  Key constants: `32767` (15-bit max), `524287` (19-bit max), right shifts `7`/`3` or runtime `a7` (`sh`), and branch-specialized paths for `filterSize == 4/8/>8`.
- **Dependencies:** `libavcodec/loongarch/loongson_asm.S` macros (`function/endfunc`), LSX/LASX ISA semantics, FFmpeg `SwsInternal` call ABI (args: `dst`, `dstW`, `src`, `filter`, `filterPos`, `filterSize`, optional `sh`).
- **Integration role:** Core compute kernels behind LoongArch `hyScale/hcScale` function pointers selected in init code; range-conversion functions are prepared for init wiring but currently disabled in C init.
- **Risks:** Very high maintenance burden (duplicated control flow across 15/19-bit and 8/16-bit variants), pointer arithmetic is dense and easy to regress; clamp logic is mostly upper-bound saturation (`min(max)` style), so correctness assumes non-negative/intermediate-domain expectations from filter math.
- **Study notes:** Read by path families: `DSTW8/DSTW4/scalar tail`, then `>8` filter loops and scalar cleanup. The range converters use fixed-point affine transforms with vector body + scalar tail.

---

## `sources/multimedia/ffmpeg/libswscale/loongarch/swscale_init_loongarch.c`

- **Purpose:** Runtime CPU-feature dispatch and registration of LoongArch-optimized swscale paths.
- **Important symbols/configuration:**  
  `ff_sws_init_swscale_loongarch`, `ff_sws_init_range_convert_loongarch`, `ff_yuv2rgb_init_loongarch`, `rgb2rgb_init_loongarch`; feature gates `have_lsx`, `have_lasx`, `HAVE_LASX`.
- **Dependencies:** `swscale_loongarch.h` declarations, `SwsInternal` function pointer fields, `av_get_cpu_flags()`, pixel-format enums/macros.
- **Integration role:** Chooses LSX/LASX input/output converters and horizontal scalers, and returns YUV420P→RGB/BGR/RGBA-family conversion entrypoints for swscale pipeline.
- **Risks:** `ff_sws_init_range_convert_loongarch` is fully `#if 0` (optimization path intentionally disabled). LASX block runs after LSX and overrides prior assignments (expected, but important when debugging dispatch). Alpha-related guards in YUV420P switch are subtle and may force generic fallback in some alpha-config cases.
- **Study notes:** Dispatch precedence is LASX > LSX due ordering; `dstBpc <= 14` selects 15-bit pipeline, else 19-bit.

---

## `sources/multimedia/ffmpeg/libswscale/loongarch/swscale_lasx.c`

- **Purpose:** LASX intrinsic implementations of horizontal scaling for 8-bit and 16-bit sources to 15-bit/19-bit intermediate outputs.
- **Important symbols/configuration:**  
  Major functions: `ff_hscale_8_to_15_lasx`, `ff_hscale_8_to_19_lasx`, `ff_hscale_16_to_15_lasx`, `ff_hscale_16_to_19_lasx`.  
  Macro kernels: `SCALE_8_16/8/4/2`, `SCALE_4_16/8/4/2`, `SCALE_8`, `SCALE_16`; filter-size-specialized branches (`4`, `8`, `>8`, fallback scalar).
- **Dependencies:** `loongson_intrinsics.h`, `av_pix_fmt_desc_get`, format helpers (`isAnyRGB`, `AV_PIX_FMT_PAL8`, `AV_PIX_FMT_FLAG_FLOAT`), FFmpeg min macro (`FFMIN`).
- **Integration role:** C-level SIMD fallback/alternative to assembly kernels; selected by `swscale_init_loongarch.c` for LASX-capable CPUs.
- **Risks:** Heavy macro metaprogramming can hide indexing bugs; pointer reinterpretation (`int16_t*` to `int32_t*` for 19-bit path) requires strict ABI consistency; shift derivation depends on pixel-format descriptor and is easy to mis-tune.
- **Study notes:** Start with `filterSize == 8/4` fast paths, then inspect `>8` hybrid vector+scalar loops (`filterlen = filterSize - 7`) for correctness at tails.

---

## `sources/multimedia/ffmpeg/libswscale/loongarch/swscale_loongarch.h`

- **Purpose:** Central declaration surface for LoongArch swscale symbols (LSX + optional LASX).
- **Important symbols/configuration:** Prototypes for hscale kernels, range converters, planar RGB↔YUV helpers, yuv2plane/yuv2packed functions, and YUV420→RGB family converters; LASX declarations guarded by `#if HAVE_LASX`.
- **Dependencies:** `swscale.h`, `swscale_internal.h`, `config.h`; relies on FFmpeg function-pointer typedefs (`yuv2planar1_fn`, `yuv2packedX_fn`, etc.).
- **Integration role:** Contract between init/dispatch code and ISA-specific implementation units (`.S`, `swscale_lsx.c`, `swscale_lasx.c`, `yuv2rgb_*.c`).
- **Risks:** Declaration drift risk is high because many signatures are duplicated across ISA variants and some 19-bit APIs pass `int16_t*` that are treated as wider storage in implementations.
- **Study notes:** Use this header as map of swscale LoongArch surface area; group by subsystem (hscale, range convert, input/output init, yuv2rgb).

---

## `sources/multimedia/ffmpeg/libswscale/loongarch/swscale_lsx.c`

- **Purpose:** Thin LSX C wrappers that compute runtime shift (`sh`) for 16-bit source hscale and delegate to assembly subroutines.
- **Important symbols/configuration:** `ff_hscale_16_to_15_lsx` → `ff_hscale_16_to_15_sub_lsx`, `ff_hscale_16_to_19_lsx` → `ff_hscale_16_to_19_sub_lsx`; shift logic depends on format depth, RGB/PAL8 special-case, and float flag.
- **Dependencies:** `av_pix_fmt_desc_get`, `isAnyRGB`, pixel-format constants/flags; assembly entrypoints declared in `swscale_loongarch.h`.
- **Integration role:** Bridges C-side pixel format semantics to fixed assembly kernels that expect explicit shift argument.
- **Risks:** Any mismatch between wrapper shift policy and LASX/C generic paths can cause cross-ISA output differences; float/RGB special-casing is correctness-critical.
- **Study notes:** Compare shift formulas here with LASX counterparts to detect behavioral divergence.

---

## `sources/multimedia/ffmpeg/libswscale/loongarch/yuv2rgb_lasx.c`

- **Purpose:** LASX vectorized YUV420-family to RGB/BGR/RGBA/BGRA/ARGB/ABGR conversion kernels.
- **Important symbols/configuration:** Macro-generated functions via `YUV2RGBFUNC` and `YUV2RGBFUNC32`; coefficient load from `SwsInternal` (`yOffset/uOffset/vOffset`, `yCoeff/ugCoeff/vgCoeff/ubCoeff/vrCoeff`), and packed-store helpers (`RGB_PACK`, `RGB32_PACK`).
- **Dependencies:** `loongson_intrinsics.h`, `swscale_loongarch.h`, swscale coefficient tables/state in `SwsInternal`.
- **Integration role:** Selected by `ff_yuv2rgb_init_loongarch` for LASX and matching src/dst pixel formats.
- **Risks:** Remainder handling is branchy and format-specific (`res` cases like 6/4/2); correctness depends on width assumptions typical of subsampled YUV. Macro expansion makes debugging lane-order/store bugs harder.
- **Study notes:** Verify in three stages: YUV load/expand, coefficient math with clipping, then channel pack/store ordering per output format.

---

## `sources/multimedia/ffmpeg/libswscale/loongarch/yuv2rgb_lsx.c`

- **Purpose:** LSX implementation of same YUV420→RGB family, with SIMD main loop plus scalar table-based remainder path.
- **Important symbols/configuration:** `YUV2RGB(...)` macro pipeline, 24-bit/32-bit pack+store helpers, scalar tail using `c->table_rV/table_gU/table_gV/table_bU`; generated funcs: `yuv420_{rgb24,bgr24,rgba32,bgra32,argb32,abgr32}_lsx`.
- **Dependencies:** `loongson_intrinsics.h`, swscale lookup tables in `SwsInternal`, format macros/constants.
- **Integration role:** LSX fallback when LASX unavailable; selected in init dispatch.
- **Risks:** Mixed SIMD + lookup-table tail means two computation paths must stay numerically aligned; residual loop processes 2 pixels at a time (`res = (dst_w & 15) >> 1`), so odd-width behavior relies on upstream format constraints.
- **Study notes:** This file is useful as a more readable reference for LASX behavior because remainder logic is explicit and scalar-checked.

