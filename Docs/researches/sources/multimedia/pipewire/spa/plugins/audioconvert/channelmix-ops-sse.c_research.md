# Research: sources/multimedia/pipewire/spa/plugins/audioconvert/channelmix-ops-sse.c

Source group: `group-025577-297198e708d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/channelmix-ops-sse.c`
- **Purpose:** SSE implementation of channel mixing kernels (copy/scale, N→M matrix mix, stereo upmix/downmix variants, LR4 filtering, PSD delay+convolution path).
- **Important symbols/config:** `vol_sse`, `conv_sse`, `avg_sse`, `sub_sse`, `lr4_process_sse`, `lr4_process_2_sse`, `delay_convolve_run_sse`; uses `CHANNELMIX_FLAG_ZERO`, `CHANNELMIX_UPMIX_PSD`, per-route matrix coefficients.
- **Dependencies:** `channelmix-ops.h` (`struct channelmix`, matrix macro), `crossover` LR4 state (`struct lr4`), SSE intrinsics (`xmmintrin.h`), SPA alignment/macros.
- **Integration role:** Registered by `channelmix-ops.c` table for SSE-capable CPUs; serves hot path for common layouts (2↔3.1/5.1/7.1, 5.1→2, generic N→M fallback with SSE).
- **Risks:** alignment-sensitive fast paths with scalar fallback complexity; denormal/NaN handling only partially sanitized (`isnormal` on LR4 states, not all intermediate buffers); VLA stack usage in `conv_sse`/`channelmix_f32_n_m_sse`; manual ring-buffer wrap logic in PSD path is error-prone.
- **Study notes:** Track how `mix->matrix` and `mix->lr4[]` are prepared in `impl_channelmix_reconfigure`; PSD path behavior depends on `mix->taps`, `mix->delay`, `mix->buffer_size`.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/channelmix-ops.c`
- **Purpose:** Core channelmix policy + runtime dispatch: choose function by channel layout/CPU flags, build routing matrix, apply normalization/filters, allocate per-instance state.
- **Important symbols/config:** `channelmix_table`, `find_channelmix_info`, `impl_channelmix_reconfigure`, `impl_channelmix_set_volume`, defaults (`CHANNELMIX_DEFAULT_*`), constants (`SQRT1_2`, `SQRT3_2`, etc.).
- **Dependencies:** SPA audio masks/types/logging/cpu flags, `channelmix-ops.h`, `hilbert.h` (PSD taps), `crossover.h` (`lr4_set`).
- **Integration role:** Entry point via `channelmix_init/reset`; establishes `mix->process`, matrices (`matrix_orig` + scaled `matrix`), LR4 config, delay/tap buffers.
- **Risks:** large branching matrix policy is hard to reason about; mask-shifting conventions (`_SH`) must stay consistent with SPA channel enums; normalization only triggered in selected cases and may differ from user expectations.
- **Study notes:** Read in order: `channelmix_init` → `impl_channelmix_reconfigure` → `impl_channelmix_set_volume`; inspect logs emitted for matrix rows to validate routing decisions.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/channelmix-ops.h`
- **Purpose:** Public/internal channelmix contract: masks, defaults, `struct channelmix`, function declarations, lightweight helpers/macros.
- **Important symbols/config:** `MASK_*` layout masks, `CHANNELMIX_OPTION_*`, `CHANNELMIX_UPMIX_*`, runtime flags (`ZERO`, `IDENTITY`, `EQUAL`, `COPY`), `CHANNELMIX_DEF_MATRIX`.
- **Dependencies:** SPA defs/audio raw channel enums, `crossover.h` for LR4 state.
- **Integration role:** Shared ABI between generic logic and arch backends (`c`, `sse`, `avx` declarations).
- **Risks:** mask macros include `UNKNOWN` in some presets (behavior depends on caller masks); matrix pointer casting macro assumes contiguous allocated layout from `channelmix_init`.
- **Study notes:** Treat this as source of truth for tunables (`center_level`, `surround_level`, `lfe_level`, `rear_delay`, `hilbert_taps`).

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/crossover.c`
- **Purpose:** LR4 filter state initializer/reset wrapper.
- **Important symbols/config:** `lr4_set(struct lr4*, enum biquad_type, float freq)`; sets biquad coefficients and clears history.
- **Dependencies:** `biquad_set` via `crossover.h`/`biquad.h`.
- **Integration role:** Called by channelmix reconfigure when FC/LFE lowpass filtering is enabled/disabled.
- **Risks:** none obvious; correctness depends on `biquad_set` semantics and normalized frequency input.
- **Study notes:** LR4 runtime processing is in channelmix SIMD/C backends; this file only configures state.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/crossover.h`
- **Purpose:** Defines LR4 filter state structure and setter API.
- **Important symbols/config:** `struct lr4 { bq, x1,x2,y1,y2,active }`.
- **Dependencies:** `biquad.h`, `stdbool.h`.
- **Integration role:** Shared state shape used by channelmix processors.
- **Risks:** comments imply two cascaded biquads; any backend update must preserve this recurrence/state layout.
- **Study notes:** Map `x1/x2/y1/y2` to direct-form recurrence in `lr4_process_*`.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/dbesi0.c`
- **Purpose:** Double-precision approximation for modified Bessel function `I0(x)`.
- **Important symbols/config:** `static double dbesi0(double x)`; piecewise polynomial tables `a`, `b`, `c` across magnitude ranges.
- **Dependencies:** `math.h` (`fabs`, `sqrt`, `exp`).
- **Integration role:** Standalone numerical helper (likely consumed by another DSP module; not externally visible here because `static`).
- **Risks:** static/internal linkage means unused if not included in same TU; approximation validity relies on original coefficient source.
- **Study notes:** Range split: `<8.5`, `<12.5`, else asymptotic branch.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/fmt-ops-avx2.c`
- **Purpose:** AVX2-accelerated format conversion kernels (int PCM ↔ planar float, endian-swapped variants, interleaved/deinterleaved channel patterns).
- **Important symbols/config:** conversion families `conv_s16*_to_f32d_*_avx2`, `conv_s24*_to_f32d_*`, `conv_s32*_to_f32d_*`, `conv_f32d_to_s32_*`, `conv_f32d_to_s16*`; helper macros for clamp/bswap/transposition.
- **Dependencies:** `fmt-ops.h` scales/macros/types, `SPA_CPU_FLAG_SLOW_GATHER` behavior, AVX2 intrinsics.
- **Integration role:** Selected by `fmt-ops.c` when CPU has AVX2; often preferred over SSE2 for throughput.
- **Risks:** many manual lane-shuffle paths; subtle bugs possible in packing/unpacking or endian conversion; mixed aligned/unaligned loads/stores require careful pointer guarantees.
- **Study notes:** Compare gather vs non-gather branches (`SLOW_GATHER` flag) for architecture-specific performance tuning.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/fmt-ops-c.c`
- **Purpose:** Scalar reference implementation for broad format conversions, copy/clear, dithering noise generation, and noise-shaped quantization.
- **Important symbols/config:** macro-generated families (`MAKE_*`), noise generators (`rect`, `tri`, `tri_hf`, `pattern`), shaper logic (`SHAPER`, `conv_f32d_to_*_shaped_c`).
- **Dependencies:** `fmt-ops.h` conversion macros/types, `law.h` (A-law/u-law), SPA helpers.
- **Integration role:** universal fallback and baseline correctness path; also used for formats/paths without SIMD coverage.
- **Risks:** macro expansion volume can hide mistakes; noise/chunk loops assume `noise_size`-bounded update semantics from `convert_update_noise`.
- **Study notes:** This file is the best semantic reference for expected behavior before optimizing in SIMD backends.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/fmt-ops-neon.c`
- **Purpose:** ARM NEON implementations for high-traffic S16 ↔ F32 planar/interleaved conversions.
- **Important symbols/config:** `conv_s16_to_f32d_2_neon`, `conv_s16_to_f32d_neon`, `conv_f32d_to_s16_neon` plus 1/2-channel-stride helpers; extensive inline assembly with AArch64 and ARMv7 branches.
- **Dependencies:** `fmt-ops.h`, `arm_neon.h`, architecture-specific asm constraints.
- **Integration role:** preferred on ARM when `SPA_CPU_FLAG_NEON` present; mapped in `fmt-ops.c`.
- **Risks:** inline asm portability/maintenance burden; correctness sensitive to stride and remainder loops.
- **Study notes:** AArch64 path uses saturating float→int (`fcvtns` + narrowing); older ARM path uses bias-based rounding.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/fmt-ops-rvv.c`
- **Purpose:** RISC-V Vector (RVV) conversion kernels for selected S16/S32/F32 paths.
- **Important symbols/config:** low-level asm helpers `f32_to_s16`, `f32d_to_s16`, `s16_to_f32d`, `s32_to_f32d`, `f32d_to_s32`; public wrappers `conv_*_rvv`.
- **Dependencies:** `fmt-ops.h`, `HAVE_RVV`, RVV inline assembly (`vsetvli`, `vlse*`, `vsse*`).
- **Integration role:** optional fast path chosen by CPU flag `SPA_CPU_FLAG_RISCV_V`.
- **Risks:** hard-coded float constants in integer form are opaque; minimal clamping in some paths vs x86 implementations; fallback threshold (`<=4` samples) may fragment behavior.
- **Study notes:** Verify scaling constants against `fmt-ops.h` definitions during audit.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/fmt-ops-sse2.c`
- **Purpose:** SSE2 backend for many conversions + noise generation + (de)interleave helpers.
- **Important symbols/config:** broad set: `conv_s16/s24/s32_to_f32d_*`, `conv_f32d_to_s16/s32_*`, noise methods (`conv_noise_*_sse2`), interleave/deinterleave `32`/`32s`.
- **Dependencies:** `fmt-ops.h`, SSE2 intrinsics, byte-swap helpers/macros.
- **Integration role:** key x86 baseline SIMD backend used when AVX2 unavailable; also referenced by SSE4.1/SSSE3 files.
- **Risks:** very high surface area; manual transpose and partial-lane stores are fragile; some functions explicitly note test gaps (`conv_f32d_to_s32_1s_noise_sse2`).
- **Study notes:** Cross-check scalar tail handling and endian variants against C reference macros for each format.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/fmt-ops-sse41.c`
- **Purpose:** SSE4.1-optimized S24→F32P conversion dispatcher, mainly improving single-channel gather/insertion case.
- **Important symbols/config:** `conv_s24_to_f32d_1s_sse41`, `conv_s24_to_f32d_sse41`; external links to SSE2/SSSE3 helpers.
- **Dependencies:** `fmt-ops.h`, `smmintrin.h`, plus `conv_s24_to_f32d_2s_sse2` and `conv_s24_to_f32d_4s_ssse3`.
- **Integration role:** mixed backend that composes best available SIMD width by channel count.
- **Risks:** cross-TU symbol dependency on non-static helper names; build/link regressions if signatures diverge.
- **Study notes:** Good example of incremental ISA layering (SSSE3 for 4ch, SSE2 for 2ch, SSE4.1 for 1ch).

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/fmt-ops-ssse3.c`
- **Purpose:** SSSE3 specialization for 4-channel S24→F32P using byte-shuffle unpack.
- **Important symbols/config:** `conv_s24_to_f32d_4s_ssse3`, dispatcher `conv_s24_to_f32d_ssse3`.
- **Dependencies:** `fmt-ops.h`, `tmmintrin.h`; falls back to SSE2 single-channel helper.
- **Integration role:** performance specialization consumed directly or via SSE4.1 dispatcher.
- **Risks:** byte-shuffle mask correctness is critical; relies on unaligned loads of packed 24-bit samples.
- **Study notes:** Compare mask approach with AVX2 gather implementation for tradeoffs on modern x86.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/fmt-ops.c`
- **Purpose:** Central conversion engine initializer/dispatcher (format pair + channels + CPU flags + dither/shaper policy), plus memory/state setup.
- **Important symbols/config:** `conv_table`, `find_conv_info`, `clear_table`, `noise_table`, `dither_info`, `convert_init`, `need_dither`.
- **Dependencies:** `fmt-ops.h`, SPA cpu/format/overflow helpers, libc allocation/random.
- **Integration role:** entry point for setting `convert` function pointers (`process`, `clear`, `update_noise`, `free`) and buffers (`noise`, RNG state, shapers).
- **Risks:** large static table order controls precedence; duplicate entries and flag matching (`conv_flags`) can silently alter selected path; random seeding uses `random()` without explicit seed here.
- **Study notes:** To debug runtime selection, inspect `conv->func_name`, `func_cpu_flags`, `noise_method`, and dither-derived `conv_flags`.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/fmt-ops.h`
- **Purpose:** Core format-conversion definitions: scaling/clamping macros, packed 24-bit types, converter state struct/API, and function declarations.
- **Important symbols/config:** `ITOF`/`FTOI`, `S16/S24/S32` scale constants, endian conversion macros, `struct convert`, dither/noise enums, `convert_*` helper macros.
- **Dependencies:** SPA defs/endian/string utils, `math.h`.
- **Integration role:** foundational contract shared by all C/SIMD backends and `convert_init`.
- **Risks:** macro-heavy math can hide precision/sign subtleties; some macros include trailing semicolons (style hazards in complex expressions).
- **Study notes:** Validate scale constants and min/max bounds first when auditing clipping or quantization issues.

## FILE: `sources/multimedia/pipewire/spa/plugins/audioconvert/hilbert.h`
- **Purpose:** Inline helpers for generating Hilbert FIR taps (windowing + odd-symmetric coefficient generation + reversal).
- **Important symbols/config:** `blackman_window`, `hilbert_generate`, `reverse_taps`.
- **Dependencies:** `math.h`, `errno.h`, `SPA_SWAP`.
- **Integration role:** used by `channelmix_init` when PSD upmix/hilbert taps are enabled (`hilbert_taps > 0`).
- **Risks:** `hilbert_generate` requires odd tap count; caller must respect return value and tap bounds.
- **Study notes:** In this codebase, tap count is forced odd and clamped in `channelmix_init`, so generation preconditions are satisfied.

