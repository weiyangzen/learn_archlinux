# Research: sources/multimedia/ffmpeg/libswscale/loongarch/rgb2rgb_lasx.c

Source group: `group-023618-32d0f560173c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libswscale/loongarch/Makefile`
- **Purpose:** Declares LoongArch-specific `libswscale` objects and gates them by CPU SIMD level (LSX/LASX) and `CONFIG_SWSCALE`.
- **Important symbols/config:**
  - `OBJS-$(CONFIG_SWSCALE)`: common LoongArch init object.
  - `LSX-OBJS-*` and `LASX-OBJS-*`: ISA-specialized implementations.
- **Dependencies:** FFmpeg build system feature flags (`CONFIG_SWSCALE`) and architecture feature selection.
- **Integration role:** Controls which optimized source files are compiled/linked, directly enabling function-pointer wiring in init code.
- **Risks:** Misconfigured CPU feature flags can silently fall back to slower generic paths or miss symbols expected by init code.
- **Study notes:** Treat this as the map of optimization coverage; use it first when tracing “why path X is/not active.”

## `sources/multimedia/ffmpeg/libswscale/loongarch/input.S`
- **Purpose:** Hand-written LSX/LASX assembly kernels for input-side unpack/convert operations before scaling.
- **Important symbols/config:**
  - Planar RGB conversion: `planar_rgb_to_y_lsx`, `planar_rgb_to_uv_lsx`.
  - Packed/semi-planar chroma splitters: `yuy2ToUV_*`, `yvy2ToUV_*`, `uyvyToUV_*`, `nv12ToUV_*`, `nv21ToUV_*`.
  - Alpha extraction to 16-bit plane: `abgrToA_*`, `rgbaToA_*`.
  - Width-tail handling in 8/4/scalar loops is explicit and repeated.
- **Dependencies:** `loongson_asm.S` macro layer; ABI register conventions; `rgb2yuv` coefficient layout.
- **Integration role:** Provides low-level implementations assigned by `ff_sws_init_input_lsx/lasx`.
- **Risks:** High maintenance burden (duplicate LSX/LASX logic), tail-path correctness/stride assumptions, and coefficient-index coupling.
- **Study notes:** Verify channel order assumptions carefully (YUYV/YVYU/UYVY and NV12/NV21 swap logic) when debugging color artifacts.

## `sources/multimedia/ffmpeg/libswscale/loongarch/input_lasx.c`
- **Purpose:** LASX intrinsics implementations for planar RGB→Y/UV and LASX input-path initializer.
- **Important symbols/config:**
  - Kernels: `planar_rgb_to_uv_lasx`, `planar_rgb_to_y_lasx`.
  - Init hook: `ff_sws_init_input_lasx`.
  - Uses `RGB2YUV_SHIFT`, `RY/GY/BY`, `RU/GU/BU`, `RV/GV/BV` indices.
- **Dependencies:** `swscale_loongarch.h`, `loongson_intrinsics.h`, `SwsInternal`, `AVPixelFormat`.
- **Integration role:** Wires LASX assembly/C kernels into `SwsInternal` function pointers (`chrToYV12`, `readChrPlanar`, `alpToYV12`) based on source format and alpha need.
- **Risks:** Coefficient/index mismatches would break color conversion globally; scalar fallback path must match vector rounding behavior.
- **Study notes:** Good reference for readable LASX math equivalent of assembly kernels.

## `sources/multimedia/ffmpeg/libswscale/loongarch/input_lsx.c`
- **Purpose:** LSX input-path function-pointer initialization only.
- **Important symbols/config:** `ff_sws_init_input_lsx` switch on `src_format`, plus `c->needAlpha` branch.
- **Dependencies:** LSX assembly symbols from `input.S` and shared `SwsInternal` API.
- **Integration role:** Selects LSX variants for chroma extraction, planar chroma read, and alpha extraction.
- **Risks:** Pure dispatch logic; main risk is missing format cases or divergence from LASX init behavior.
- **Study notes:** Compare this file against LASX init to validate parity across ISA tiers.

## `sources/multimedia/ffmpeg/libswscale/loongarch/output.S`
- **Purpose:** Assembly kernels for planar YUV output plane generation with dithering/filter accumulation.
- **Important symbols/config:**
  - `yuv2planeX_8_lsx` (multi-tap filter path).
  - `yuv2plane1_8_lsx` and `yuv2plane1_8_lasx` (single-source path).
  - Dither selection via `offset & 7` patterns.
- **Dependencies:** `loongson_asm.S`, filter buffer layout from swscale core.
- **Integration role:** Called via output init routines as fast plane writers for 8-bit outputs.
- **Risks:** Complex tail rewinding/address adjustment logic can be fragile; correctness depends on exact fixed-point shifts and clip behavior.
- **Study notes:** Useful to understand fixed-point pipeline (`<<12`, accumulate, `>>19`, clip).

## `sources/multimedia/ffmpeg/libswscale/loongarch/output_lasx.c`
- **Purpose:** LASX intrinsics output-side conversion suite: planar write, YUV→packed RGB templates, full-range variants, and dispatcher.
- **Important symbols/config:**
  - Planar: `yuv2planeX_8_lasx`.
  - Template families: `yuv2rgb_*_template_lasx`, `yuv2rgb_full_*_template_lasx`.
  - Macro-generated wrappers: `YUV2RGBWRAPPER*`.
  - Init: `ff_sws_init_output_lasx`.
  - Behavior gates: `SWS_FULL_CHR_H_INT`, `CONFIG_SMALL`, `CONFIG_SWSCALE_ALPHA`.
- **Dependencies:** Swscale lookup tables (`table_rV/gU/gV/bU`), dither tables/errors, pixel-format enums, LoongArch LASX intrinsics.
- **Integration role:** Core optimized output backend for many packed RGB targets; function pointers populated per destination format and alpha policy.
- **Risks:** Extremely macro-heavy and duplicated logic increases regression risk; subtle arithmetic/rounding parity with generic C path is critical; several spots merit verification for possible symbol typos in this snapshot.
- **Study notes:** Start from `ff_sws_init_output_lasx`, then trace chosen wrapper to template to understand one format end-to-end.

## `sources/multimedia/ffmpeg/libswscale/loongarch/output_lsx.c`
- **Purpose:** LSX counterpart of LASX output conversion backend.
- **Important symbols/config:**
  - Same structure as LASX: `yuv2rgb_*_template_lsx`, `yuv2rgb_full_*_template_lsx`, wrapper macros, `ff_sws_init_output_lsx`.
  - Uses LSX intrinsics/macros (`WRITE_YUV2RGB_LSX`, `YUVTORGB_*`).
- **Dependencies:** Same swscale tables/config as LASX plus LSX intrinsic API.
- **Integration role:** Provides optimized output on LSX-capable CPUs when LASX is unavailable.
- **Risks:** High drift risk vs LASX due to near-duplicate codebases; check for copy/paste inconsistencies in low-frequency branches/tails.
- **Study notes:** Best reviewed in parallel with LASX file (diff-by-structure, not line-by-line) to catch logic mismatches.

## `sources/multimedia/ffmpeg/libswscale/loongarch/rgb2rgb_lasx.c`
- **Purpose:** LASX-optimized byte-plane interleaving helper.
- **Important symbols/config:** `ff_interleave_bytes_lasx(src1, src2, dest, width, height, strides...)`.
- **Dependencies:** LASX intrinsics and swscale/rgb2rgb integration points that call this helper.
- **Integration role:** Accelerates combining two planar byte streams into interleaved output (e.g., UV-style packing patterns).
- **Risks:** Width tail and stride progression are straightforward but essential; incorrect stride assumptions would corrupt rows.
- **Study notes:** Small, self-contained kernel; good first target for benchmarking or validation harnesses.

