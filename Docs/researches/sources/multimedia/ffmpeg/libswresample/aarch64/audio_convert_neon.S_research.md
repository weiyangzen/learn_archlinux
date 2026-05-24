# Research: sources/multimedia/ffmpeg/libswresample/aarch64/audio_convert_neon.S

Source group: `group-023605-1195ef4ed08d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libswresample/aarch64/Makefile`
- **Purpose:** Registers AArch64 libswresample objects and NEON-specific objects in FFmpeg build logic.
- **Important symbols/config:** `OBJS`, `OBJS-$(CONFIG_NEON_CLOBBER_TEST)`, `NEON-OBJS`.
- **Dependencies:** FFmpeg’s configure-time vars (`CONFIG_NEON_CLOBBER_TEST`) and arch feature grouping (`NEON-OBJS`).
- **Integration role:** Ensures init C files always build for AArch64, while NEON asm/test code is conditionally included.
- **Risks:** Mis-set config flags can silently skip SIMD paths or NEON clobber tests.
- **Study notes:** Track how `NEON-OBJS` is consumed in top-level FFmpeg make rules to understand when `.S` files are assembled.

### `sources/multimedia/ffmpeg/libswresample/aarch64/audio_convert_init.c`
- **Purpose:** Runtime dispatch for AArch64 NEON audio conversion routines.
- **Important symbols/config:** `swri_audio_convert_init_aarch64`, `ac->simd_f`, `ac->in_simd_align_mask`, `ac->out_simd_align_mask`, `have_neon(av_get_cpu_flags())`.
- **Dependencies:** `libavutil` CPU detection, `AudioConvert` internals, external asm entry points (`swri_oldapi_conv_*_neon`).
- **Integration role:** Chooses conversion function by `(out_fmt, in_fmt, channels)` and enables 16-byte alignment expectations.
- **Risks:** Channel count for `nch` path is inferred by scanning `src[]` until NULL; correctness depends on caller-provided plane pointer termination. Format-condition readability is dense and easy to misread.
- **Study notes:** Map each selected wrapper (`conv_flt_to_s16_neon`, `conv_fltp_to_s16_*`) to exact data layout assumptions in call sites.

### `sources/multimedia/ffmpeg/libswresample/aarch64/audio_convert_neon.S`
- **Purpose:** Hand-optimized NEON implementations for float/planar-float to signed-16 conversion.
- **Important symbols/config:**  
  `swri_oldapi_conv_flt_to_s16_neon`,  
  `swri_oldapi_conv_fltp_to_s16_2ch_neon`,  
  `swri_oldapi_conv_fltp_to_s16_nch_neon`.
- **Dependencies:** AArch64 NEON ISA, FFmpeg asm macro layer (`libavutil/aarch64/asm.S`), C wrappers in `audio_convert_init.c`.
- **Integration role:** Provides hot-path SIMD kernels used when CPU NEON is present and format/channel patterns match.
- **Risks:** Very branch-dense control flow and reused numeric labels increase maintenance risk. Kernels assume block-oriented lengths (initial `len -= 8` pattern) and rely on caller contracts for safe bounds/alignment.
- **Study notes:** Key numeric behavior is `fcvtzs ... #31` then narrowing/packing (`sqrshrn`, `sri`) for fixed-point-style float→s16 conversion with saturation/rounding semantics.

### `sources/multimedia/ffmpeg/libswresample/aarch64/neontest.c`
- **Purpose:** NEON register clobber validation wrapper for `swr_convert`.
- **Important symbols/config:** `wrap(swr_convert(...))`, `testneonclobbers`.
- **Dependencies:** `libavutil/aarch64/neontest.h` harness and `libswresample/swresample.h`.
- **Integration role:** Built only with `CONFIG_NEON_CLOBBER_TEST`; used to catch ABI/register-preservation issues in NEON code.
- **Risks:** Test-only path; can drift from production behavior if not regularly enabled in CI/debug builds.
- **Study notes:** Useful when adding/changing asm to verify callee-saved SIMD register discipline.

### `sources/multimedia/ffmpeg/libswresample/aarch64/resample.S`
- **Purpose:** NEON dot-product/filter primitives for resampling (float and s16 variants).
- **Important symbols/config:**  
  `ff_resample_common_apply_filter_x4_float_neon`,  
  `ff_resample_common_apply_filter_x8_float_neon`,  
  `ff_resample_common_apply_filter_x4_s16_neon`,  
  `ff_resample_common_apply_filter_x8_s16_neon`.
- **Dependencies:** Called from C template-generated resample loops; expects lengths aligned to 4/8 blocks selected by caller.
- **Integration role:** Computes SIMD-accelerated partial convolution accumulators and stores one output scalar per call.
- **Risks:** No internal remainder handling; correctness depends on caller using aligned-length entry and scalar tail fallback.
- **Study notes:** `x8` versions process two vectors per loop; final horizontal reduction uses `faddp` (float) or `addp` (s16 accumulators).

### `sources/multimedia/ffmpeg/libswresample/aarch64/resample_init.c`
- **Purpose:** Generates and installs AArch64 NEON-backed `resample_common` implementations for float and s16 planar formats.
- **Important symbols/config:** `DECLARE_RESAMPLE_COMMON_TEMPLATE`, `ff_resample_common_*_neon`, `swri_resample_dsp_aarch64_init`, `c->dsp.resample_common`.
- **Dependencies:** `ResampleContext` fields (`filter_length`, `phase_count`, `filter_bank`, stepping params), NEON asm helpers, CPU feature detection.
- **Integration role:** Main C loop manages phase/index progression and scalar tail; NEON helpers accelerate aligned filter chunks.
- **Risks:** Arithmetic/state update is subtle (`frac/index/sample_index` stepping), so off-by-one bugs are easy when modifying. s16 path depends on rounding/clipping macro behavior (`av_clip_int16`).
- **Study notes:** The template is the central control logic; asm is only a block-accumulator microkernel. Verify format-specific output macro semantics before changing fixed-point rounding.

