# Research: sources/multimedia/ffmpeg/libswresample/arm/audio_convert_neon.S

Source group: `group-023606-4d869d23db95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libswresample/arm/Makefile`
- **Purpose:** ARM-specific build wiring for `libswresample`.
- **Important symbols/config:** `OBJS` always includes `audio_convert_init.o` and `resample_init.o`; `NEON-OBJS` adds NEON assembly (`audio_convert_neon.o`, `resample.o`); `OBJS-$(CONFIG_NEON_CLOBBER_TEST)` conditionally adds `neontest.o`.
- **Dependencies/integration:** Hooks ARM C init code + NEON asm into the library build; clobber test is compile-time gated.
- **Risks:** Mis-set config flags can silently disable optimized paths or test coverage.
- **Study notes:** Read alongside top-level FFmpeg make rules to see when `NEON-OBJS` is selected.

### `sources/multimedia/ffmpeg/libswresample/arm/audio_convert_init.c`
- **Purpose:** Runtime dispatch for ARM audio-convert SIMD functions.
- **Important symbols/config:** `swri_audio_convert_init_arm`; function pointer `ac->simd_f`; NEON wrappers `conv_flt_to_s16_neon`, `conv_fltp_to_s16_2ch_neon`, `conv_fltp_to_s16_nch_neon`; `have_neon(av_get_cpu_flags())`.
- **Dependencies:** `AudioConvert` (internal swresample struct), `AVSampleFormat`, ARM CPU feature helpers.
- **Integration role:** Selects conversion kernel by input/output format and channel count, then sets alignment masks (`15`) when SIMD is active.
- **Risks:** `conv_fltp_to_s16_nch_neon` infers channel count by scanning `src[]` until null (`SWR_CH_MAX` bound), so correctness depends on caller-provided pointer layout; format-condition logic is compact and easy to misread.
- **Study notes:** Map each format pair to the exact asm symbol in `audio_convert_neon.S` and verify caller contracts for planar/packed buffers.

### `sources/multimedia/ffmpeg/libswresample/arm/audio_convert_neon.S`
- **Purpose:** NEON assembly implementations for float-to-s16 conversion (packed, stereo planar-to-interleaved, and generic N-channel planar-to-interleaved).
- **Important symbols/config:** `swri_oldapi_conv_flt_to_s16_neon`, `swri_oldapi_conv_fltp_to_s16_2ch_neon`, `swri_oldapi_conv_fltp_to_s16_nch_neon`.
- **Dependencies:** ARM NEON ISA, FFmpeg `asm.S` macros, ABI/register conventions from C wrappers.
- **Integration role:** Hot-path numeric conversion/interleave backend selected by `audio_convert_init.c`.
- **Risks:** Heavily tuned loop structure assumes specific block processing patterns (8/16-sample chunks) and alignment expectations; maintenance/debug cost is high due to register-heavy control flow.
- **Study notes:** Focus on instruction intent: `vcvt.s32.f32 #31` (scale float), `vqrshrn.s32 #16` (rounded saturating narrow), `vsri/vzip` (interleave/layout packing).

### `sources/multimedia/ffmpeg/libswresample/arm/neontest.c`
- **Purpose:** NEON register clobber regression check wrapper for `swr_convert`.
- **Important symbols/config:** `wrap(swr_convert(...))`, `testneonclobbers(...)`; only built with `CONFIG_NEON_CLOBBER_TEST`.
- **Dependencies:** `libavutil/arm/neontest.h`, public `swresample.h`.
- **Integration role:** Test-only safety net ensuring NEON code preserves required register state.
- **Risks:** Not present in normal builds, so ABI/clobber regressions can slip through without this config enabled.
- **Study notes:** Useful when modifying ARM asm; enable this config in CI for architecture-specific validation.

### `sources/multimedia/ffmpeg/libswresample/arm/resample.S`
- **Purpose:** NEON dot-product kernels used by resampler core.
- **Important symbols/config:** `ff_resample_common_apply_filter_x4_float_neon`, `x8_float_neon`, `x4_s16_neon`, `x8_s16_neon`.
- **Dependencies:** NEON arithmetic (`vmla`, `vmlal`, `vpadd`), FFmpeg ARM asm macro layer.
- **Integration role:** Computes vectorized partial/full FIR accumulations; C layer handles iteration state and scalar tail.
- **Risks:** Kernels assume aligned block lengths (`4`/`8`) and no remainder handling internally; wrong caller alignment/length logic would break correctness.
- **Study notes:** Treat these as pure “accumulate filter chunk” primitives; tail processing responsibility lives in `resample_init.c`.

### `sources/multimedia/ffmpeg/libswresample/arm/resample_init.c`
- **Purpose:** Generates NEON-enabled resampling routines (float/s16) and installs them at runtime.
- **Important symbols/config:** `DECLARE_RESAMPLE_COMMON_TEMPLATE`; generated `ff_resample_common_float_neon` and `ff_resample_common_s16_neon`; init entry `swri_resample_dsp_arm_init`.
- **Dependencies:** `ResampleContext` fields (`index`, `frac`, `phase_count`, `filter_*`, `dsp.resample_common`), CPU feature detection, asm kernels from `resample.S`.
- **Integration role:** Main ARM-side orchestrator: selects x8/x4 asm path for aligned prefix, does scalar remainder, updates resampling phase state, sets DSP function pointer by sample format.
- **Risks:** Numeric behavior differs by type path (float direct vs s16 rounded/clipped via `av_clip_int16`); correctness depends on filter-length alignment math and context state updates.
- **Study notes:** Key call chain is `swri_resample_dsp_arm_init` → `c->dsp.resample_common` → asm x8/x4 helpers + scalar tail; review this before changing filter-bank or phase-step logic.

