# Research: sources/multimedia/ffmpeg/libswresample/x86/audio_convert_init.c

Source group: `group-023608-266a47c76ac7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libswresample/x86/Makefile`
- **Purpose:** Registers x86 libswresample objects for build.
- **Important config/symbols:** `X86ASM-OBJS` includes SIMD conversion/rematrix/resample sources and their init C dispatchers; `OBJS-$(CONFIG_XMM_CLOBBER_TEST)` conditionally adds `x86/w64xmmtest.o`.
- **Dependencies/integration:** Ties NASM/C x86 code into FFmpeg’s object selection pipeline.
- **Risks:** Feature-test object is only present when explicitly enabled, so ABI-clobber checks are opt-in.

## `sources/multimedia/ffmpeg/libswresample/x86/audio_convert.asm`
- **Purpose:** SIMD kernels for sample-format conversion and planar/interleaved packing/unpacking (2ch/6ch/8ch).
- **Important symbols/configuration:** Macro families `CONV`, `PACK_2CH`, `UNPACK_2CH`, `PACK_6CH`, `UNPACK_6CH`, `PACK_8CH`; scaling constants `flt2pm31`, `flt2p31`, `flt2p15`; ISA blocks via `INIT_XMM/INIT_YMM` (SSE/SSE2/SSSE3/AVX/AVX2 gates).
- **Dependencies:** `libavutil/x86/x86util.asm` macros (`cglobal`, `TRANSPOSE8x4D`, `SBUTTERFLYPS`, `cpuflag`, etc.).
- **Integration role:** Provides the concrete `ff_*_a_<isa>` / `ff_*_u_<isa>` symbols selected by `audio_convert_init.c`.
- **Risks:** Heavy macro expansion makes correctness auditing hard; alignment-sensitive fast paths fallback to unaligned entrypoints; float/int conversion rounding+saturation behavior is ISA-intrinsic and easy to regress.

## `sources/multimedia/ffmpeg/libswresample/x86/audio_convert_init.c`
- **Purpose:** Runtime CPU/format/channel dispatch for `AudioConvert::simd_f`.
- **Important symbols/configuration:** `swri_audio_convert_init_x86`, capability checks (`EXTERNAL_SSE2`, `EXTERNAL_AVX_FAST`, `EXTERNAL_AVX2_FAST`, etc.), large prototype matrix via `PROTO*` macros.
- **Dependencies:** `av_get_cpu_flags()`, `AVSampleFormat`, and assembly-exported `ff_*` conversion/pack/unpack functions.
- **Integration role:** Chooses the best SIMD converter for exact `(in_fmt, out_fmt, channels)` combinations; later checks overwrite earlier assignments (priority by code order).
- **Risks:** Dispatch table is manual and verbose (easy to miss combinations); several mappings intentionally reuse int32 lane kernels for float packing/unpacking semantics, which is non-obvious for maintenance.

## `sources/multimedia/ffmpeg/libswresample/x86/rematrix.asm`
- **Purpose:** SIMD mixing primitives for rematrixing: `mix_1_1` and `mix_2_1` for float and int16.
- **Important symbols/configuration:** Macros `MIX1_FLT`, `MIX2_FLT`, `MIX1_INT16`, `MIX2_INT16`; constants `dw1`, `w1`; aligned/unaligned entry variants.
- **Dependencies:** x86 util macros and per-ISA init (`sse`, `sse2`, optional `avx` float).
- **Integration role:** Low-level per-output-channel mixing kernels used by rematrix dispatcher.
- **Risks:** int16 path uses fixed-point coefficient/shift packing assumptions; rounding/shift math is compact but brittle if coefficient encoding changes.

## `sources/multimedia/ffmpeg/libswresample/x86/rematrix_init.c`
- **Purpose:** Initializes rematrix SIMD function pointers and SIMD-native coefficient matrix buffers.
- **Important symbols/configuration:** `swri_rematrix_init_x86`; function pointers `mix_1_1_simd`, `mix_2_1_simd`; native matrix conversion for `S16P` (packed coeff+shift) vs `FLTP` (float copy).
- **Dependencies:** `SwrContext` internals (`used_ch_layout`, `out.ch_count`, `midbuf.fmt`, `native_matrix`), `av_calloc`, CPU flag helpers.
- **Integration role:** Bridges generic rematrix coefficients into ISA-specific data layout consumed by `rematrix.asm`.
- **Risks:** Depends on exact interpretation of `native_matrix` type/casting; per-row shift derivation (`av_log2(sh)-14`) is sensitive to coefficient range and can affect clipping/noise tradeoffs.

## `sources/multimedia/ffmpeg/libswresample/x86/resample.asm`
- **Purpose:** Core SIMD resampling loops (`resample_common_*`, `resample_linear_*`) for int16/float/double across multiple ISAs.
- **Important symbols/configuration:** `RESAMPLE_FNS` macro emits ABI-specific code for x86-32/x86-64 + Unix/Win; uses `ResampleContext` field offsets, constants `pf_1`, `pdbl_1`, `pd_0x4000`; optional AVX/FMA/XOP specializations.
- **Dependencies:** `x86util.asm` helpers, CPU feature macro branches, and strict struct layout agreement with C `ResampleContext`.
- **Integration role:** Hot-path FIR/filterbank accumulation and linear interpolation kernels used by resample DSP dispatch.
- **Risks:** Very layout-coupled (field-order drift in C struct would silently break ASM); mixed integer/floating pipelines and platform-specific register conventions raise maintenance/debug cost; return value intentionally undefined when `update_ctx==0` (documented in comments).

## `sources/multimedia/ffmpeg/libswresample/x86/resample_init.c`
- **Purpose:** Runtime selection of resampling DSP function pointers by sample format and CPU capability.
- **Important symbols/configuration:** `swri_resample_dsp_x86_init`, extern declarations `ff_resample_common_*` / `ff_resample_linear_*`, feature checks (`SSE2`, `XOP`, `AVX_FAST`, `FMA3_FAST`, `FMA4`).
- **Dependencies:** `ResampleContext::format` and `c->dsp` function table.
- **Integration role:** Connects high-level resampler to best available assembly kernel.
- **Risks:** Ordering-based override policy (later ISA wins) must remain intentional; assumes generic fallback exists elsewhere if no SIMD path is selected.

## `sources/multimedia/ffmpeg/libswresample/x86/w64xmmtest.c`
- **Purpose:** Win64 ABI safety test wrapper ensuring `swr_convert` does not clobber non-volatile XMM registers.
- **Important symbols/configuration:** `wrap(...)` macro and `testxmmclobbers(...)`.
- **Dependencies:** `libavutil/x86/w64xmmtest.h` test harness and `swr_convert` API.
- **Integration role:** QA/debug artifact, enabled only with `CONFIG_XMM_CLOBBER_TEST`.
- **Risks:** None for production behavior; only affects test coverage when compiled in.

