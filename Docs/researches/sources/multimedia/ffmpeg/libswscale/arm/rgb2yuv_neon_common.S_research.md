# Research: sources/multimedia/ffmpeg/libswscale/arm/rgb2yuv_neon_common.S

Source group: `group-023617-02836963d1fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libswscale/arm/Makefile`
- **Purpose**: Declares ARM-specific `libswscale` object files and NEON-optimized objects for build inclusion.
- **Important symbols/config**:
  - `OBJS += arm/swscale.o arm/swscale_unscaled.o`
  - `NEON-OBJS += arm/rgb2yuv_neon_32.o arm/rgb2yuv_neon_16.o arm/hscale.o arm/output.o arm/yuv2rgb_neon.o`
- **Dependencies**: FFmpeg build system feature gating for ARM/NEON; these objects rely on corresponding C/ASM symbols being compiled and linkable.
- **Integration role**: Build-time switchboard connecting runtime CPU-dispatch code (`swscale*.c`) to optimized assembly implementations.
- **Risks**: Object list drift (missing/extra `.o`) can silently disable acceleration or break link stage.
- **Study notes**: Start here when tracing “why an optimized symbol is/isn’t present” in final binary.

---

### `sources/multimedia/ffmpeg/libswscale/arm/hscale.S`
- **Purpose**: Implements `ff_hscale_8_to_15_neon`, a NEON horizontal scaler from 8-bit source samples to higher-precision intermediate output.
- **Important symbols/config**:
  - Exported function: `ff_hscale_8_to_15_neon`.
  - Consumes `filter`, `filterPos`, `filterSize`; processes 2 destination pixels per outer loop.
  - Requires filter sizes divisible by 8 (inner loop decrements by 8).
  - Uses fixed-point shift/clip via `vqshrn.s32 ... #7`.
- **Dependencies**: `libavutil/arm/asm.S` macros; runtime assignment from `swscale.c`.
- **Integration role**: Hot path for horizontal luma/chroma resampling (`hyScale`/`hcScale`) when NEON path is selected.
- **Risks**:
  - Assumes alignment/loop invariants from caller; incorrect `filterSize` constraints cause incorrect behavior.
  - Fixed-point rounding choices can differ from scalar reference in edge cases.
- **Study notes**: Track accumulator flow (`q4/q5`) and the two-filter-pointer pattern (`filter`/`filter2`) to understand dual-pixel throughput.

---

### `sources/multimedia/ffmpeg/libswscale/arm/output.S`
- **Purpose**: Implements `ff_yuv2planeX_8_neon`, vertical/filter-combine output stage to 8-bit plane with dithering.
- **Important symbols/config**:
  - Exported function: `ff_yuv2planeX_8_neon`.
  - Inputs: filter taps (`filter`, `filterSize`), array of source row pointers, `dstW`, `dither`, `offset`.
  - Supports dither offset branch for `offset == 0` or `3` (`vext` by 3 bytes).
  - Accumulates in 32-bit, right-shifts by 19, then saturating narrow to 8-bit.
- **Dependencies**: `libavutil/arm/asm.S`; hooked by `swscale.c` when `dstBpc == 8`.
- **Integration role**: Final plane synthesis stage after intermediate filtering in scaling pipeline.
- **Risks**:
  - Width loop is 8-pixel granularity; tail handling depends on higher-level constraints.
  - Offset handling is intentionally narrow (0/3 assumption), so unexpected offsets would be wrong.
- **Study notes**: The `vzip + vdup coeff` pattern computes paired source rows/taps efficiently; compare with C reference for exact rounding semantics.

---

### `sources/multimedia/ffmpeg/libswscale/arm/rgb2yuv_neon_16.S`
- **Purpose**: NEON RGBX→NV12 conversion kernel using 16-bit intermediate precision path.
- **Important symbols/config**:
  - Guarded by `#if HAVE_AS_DN_DIRECTIVE`.
  - Includes `rgb2yuv_neon_common.S` and defines precision-specific macros: `init`, `compute_y_16x1`, `compute_chroma_8x1`.
  - Emits function via `loop_420sp rgbx, nv12, init, kernel_420_16x2, 16`.
  - Bias constants: Y +16, chroma +128.
- **Dependencies**: Macro framework and aliasing infrastructure in `rgb2yuv_neon_common.S`.
- **Integration role**: Lower-precision/faster variant selected by wrapper logic when accurate rounding is not requested.
- **Risks**:
  - Macro-heavy code obscures concrete register lifetimes, raising maintenance/debug cost.
  - Precision tradeoff vs 32-bit path may show small color differences.
- **Study notes**: Read alongside `_32.S`; only a few macro bodies differ, but selection semantics matter for output fidelity.

---

### `sources/multimedia/ffmpeg/libswscale/arm/rgb2yuv_neon_32.S`
- **Purpose**: NEON RGBX→NV12 conversion kernel using 32-bit accumulation for more accurate rounding.
- **Important symbols/config**:
  - Same macro framework and function-generation style as 16-bit file.
  - `compute_y_16x1`/`compute_chroma_8x1` use `vmull/vmlal` into 32-bit accumulators then narrow.
  - Emits `rgbx_to_nv12_neon_32` via `loop_420sp ... , 32`.
- **Dependencies**: `rgb2yuv_neon_common.S`, `HAVE_AS_DN_DIRECTIVE`.
- **Integration role**: “Accurate rounding” path chosen by C wrapper when `SWS_ACCURATE_RND` is set.
- **Risks**:
  - Higher instruction cost than 16-bit path.
  - Same width/chunk assumptions inherited from common loop macros.
- **Study notes**: Key difference from `_16.S` is accumulation precision and shift constants (`#15` path), not overall loop topology.

---

### `sources/multimedia/ffmpeg/libswscale/arm/rgb2yuv_neon_common.S`
- **Purpose**: Shared macro DSL for generating RGB/BGRX→NV12/NV21 NEON converters.
- **Important symbols/config**:
  - Register aliasing macros: `alias`, `alias_qw`, recursive `alias_dw_all`.
  - Function skeleton macro: `loop_420sp` (prologue, arg load, 2-line loop, epilogue).
  - Dataflow macros: `downsample`, `downsample_ars2`, `load_*`, `store_*`, `kernel_420_16x2`.
  - Coeff/bias aliases: `CO_R*`, `CO_G*`, `CO_B*`, `BIAS_Y/U/V`.
- **Dependencies**: `libavutil/arm/asm.S`; consumed by `_16.S` and `_32.S`.
- **Integration role**: Centralizes ABI handling, loop shape, and format-specific wiring; precision files plug in compute kernels.
- **Risks**:
  - Macro indirection can hide bugs across all generated functions.
  - Assumptions like 16-pixel chunking and 4-byte RGBX stride are embedded in shared code.
- **Study notes**: Treat this as the “template engine”; concrete behavior = common loop + per-precision compute macros.

---

### `sources/multimedia/ffmpeg/libswscale/arm/swscale.c`
- **Purpose**: Runtime NEON dispatch initializer for scaled conversion callbacks.
- **Important symbols/config**:
  - Declares ASM entry points: `ff_hscale_8_to_15_neon`, `ff_yuv2planeX_8_neon`.
  - `ff_sws_init_swscale_arm` checks `av_get_cpu_flags()` and `have_neon()`.
  - Installs `hyScale/hcScale` only when `srcBpc==8`, `dstBpc<=14`, and both filter sizes are multiples of 8.
  - Installs `yuv2planeX` when `dstBpc==8`.
- **Dependencies**: `SwsInternal` structure fields and libavutil ARM CPU detection.
- **Integration role**: Gatekeeper ensuring assembly paths are only used when their assumptions hold.
- **Risks**:
  - Overly strict guards reduce acceleration coverage; overly loose guards would risk wrong output/crashes.
- **Study notes**: This file explains why `hscale.S` requires `%8==0` filter sizes.

---

### `sources/multimedia/ffmpeg/libswscale/arm/swscale_unscaled.c`
- **Purpose**: Runtime NEON dispatch for unscaled format conversion paths and wrapper glue for ASM converters.
- **Important symbols/config**:
  - `rgbx_to_nv12_neon_{16,32}_wrapper` bridge `SwsInternal` slice API to ASM function signature.
  - Macro-generated wrappers for many `ff_{nv12|nv21|yuv420p|yuv422p}_to_{argb|rgba|abgr|bgra}_neon`.
  - `SET_FF_NVX_TO_RGBX_FUNC` enforces constraints:
    - no `SWS_ACCURATE_RND`,
    - even height,
    - width multiple of 16.
  - Special-case RGBA→NV12 selects 32-bit accurate or 16-bit fast path.
- **Dependencies**: CPU feature detection, `SwsInternal` coefficients/flags/formats, assembly symbols in `yuv2rgb_neon.S` and `rgb2yuv` files.
- **Integration role**: Main policy layer for when unscaled ARM NEON replacements can override generic converters.
- **Risks**:
  - Width/alignment assumptions tied to assembly over-read/over-write behavior (comment notes possible extra tail writes).
  - Macro expansion complexity can make dispatch matrix hard to audit.
- **Study notes**: Read the constraint macros first; they encode safety conditions more than performance preferences.

---

### `sources/multimedia/ffmpeg/libswscale/arm/yuv2rgb_neon.S`
- **Purpose**: NEON implementations for YUV/NV input to packed RGB(A) outputs across multiple source/destination format combinations.
- **Important symbols/config**:
  - Core math macros: `compute_premult`, `compute_color`, `compute_rgba`, `compute`.
  - Per-format argument loaders: `load_args_nv12/nv21/yuv420p/yuv422p`.
  - Chroma loaders respect input layout differences (`vld2` for NV, separate planes for YUV420p/422p).
  - Macro-generated exported functions via `declare_rgb_funcs`:
    - `ff_{nv12|nv21|yuv420p|yuv422p}_to_{argb|rgba|abgr|bgra}_neon`.
  - Processes width in 16-pixel blocks.
- **Dependencies**: Called through wrappers in `swscale_unscaled.c`; expects coefficient table and y offset/coeff from caller.
- **Integration role**: High-throughput unscaled color conversion backend for many common pixel format pairs.
- **Risks**:
  - No scalar tail path here; callers must enforce width constraints before dispatch.
  - Subsampling/stride handling correctness is split across several macros, raising regression risk if modified.
- **Study notes**: Map one generated function from macro expansion end-to-end to understand register reuse and per-line/2-line control flow.

