# Research: sources/multimedia/sof/src/audio/pcm_converter/pcm_converter_generic.c

Source group: `group-025787-59d8865d1a48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/pcm_converter/CMakeLists.txt`
- **Purpose**: Declares PCM converter compilation units for SOF audio pipeline.
- **Important symbols/configuration**:
  - Always includes `pcm_converter.c`, `pcm_converter_generic.c`, `pcm_converter_hifi3.c`.
  - Conditionally includes `pcm_remap.c` behind `CONFIG_PCM_REMAPPING_CONVERTERS`.
- **Dependencies**: Build system macro `add_local_sources`, Kconfig symbol `CONFIG_PCM_REMAPPING_CONVERTERS`.
- **Integration role**: Controls whether channel-remap converters are linked into firmware image.
- **Risks**:
  - Both generic and HiFi3 objects are always compiled; selection must be safely handled by preprocessor/runtime maps to avoid duplicate symbol issues.
- **Study notes**:
  - Check where `PCM_CONVERTER_GENERIC` / `PCM_CONVERTER_HIFI3` are defined to understand architecture-specific enablement.

## `sources/multimedia/sof/src/audio/pcm_converter/README.md`
- **Purpose**: High-level architecture note for PCM conversion subsystem.
- **Important symbols/configuration**:
  - Documents optional `pcm_remap.c` activation via `CONFIG_PCM_REMAPPING_CONVERTERS`.
- **Dependencies**: Mirrors CMake file organization.
- **Integration role**: Entry documentation for maintainers; explains generic vs HiFi3 split.
- **Risks**:
  - Summary is broad and omits many implemented formats (A-law, µ-law, float, packed formats), so it can underrepresent actual behavior.
- **Study notes**:
  - Use as orientation only; rely on `pcm_func_map` / `pcm_func_vc_map` tables for authoritative conversion coverage.

## `sources/multimedia/sof/src/audio/pcm_converter/pcm_converter.c`
- **Purpose**: Common helper layer shared by backend implementations.
- **Important symbols/configuration**:
  - `pcm_convert_as_linear(...)`: wrap-aware chunked conversion runner for linear callback converters.
  - `just_copy(...)`: delegates to `audio_stream_copy`.
- **Dependencies**:
  - `audio_stream_*` APIs for pointer, wrap, sample-byte, avail/free checks.
  - `pcm_converter_lin_func` callback type from `pcm_converter.h`.
- **Integration role**:
  - Core utility called by float conversion wrappers in generic/HiFi3 code; centralizes ring-buffer-safe stepping logic.
- **Risks**:
  - Uses `ffs(sample_bytes)-1` as log2; assumes sample sizes are powers of two.
  - Returns `-EINVAL` on insufficient source/sink space; callers must handle partial pipeline readiness.
- **Study notes**:
  - This file is format-agnostic and correctness-critical for wrap handling.

## `sources/multimedia/sof/src/audio/pcm_converter/pcm_converter_generic.c`
- **Purpose**: Portable C implementation of PCM format conversions and conversion-map registration.
- **Important symbols/configuration**:
  - Compiled under `#ifdef PCM_CONVERTER_GENERIC`.
  - Large set of `CONFIG_PCM_CONVERTER_FORMAT_*` gates controls which converters exist.
  - `pcm_func_map[]` + `pcm_func_count`: frame-format conversion dispatch table.
  - `pcm_func_vc_map[]` + `pcm_func_vc_count`: “valid bits/container bits” conversion dispatch.
  - Helper math for float conversion without compiler float-int casts: `_pcm_convert_f_to_i`, `_pcm_convert_i_to_f`, `_pcm_shift`, `PCM_ABS32`.
- **Dependencies**:
  - SOF stream/buffer/format helpers, bit/math macros, A-law/µ-law codec helpers, IPC frame enums.
- **Integration role**:
  - Baseline converter backend across architectures; supports telephony codecs, integer widths, float, packed/unpacked 24-bit, and VC/container transformations.
- **Risks**:
  - Many right-shift downsamples use truncation or specific rounding macros; audio quality differences can appear across paths.
  - High macro-gating complexity risks config-dependent missing routes.
  - `pcm_convert_s24_c32_to_s24_c24_link_gtw` odd-sample tail logic is subtle and easy to regress.
- **Study notes**:
  - Start analysis from the two mapping tables; they define real runtime reachability.
  - Distinguish frame-format conversion vs VC/container conversion paths.

## `sources/multimedia/sof/src/audio/pcm_converter/pcm_converter_hifi3.c`
- **Purpose**: Xtensa HiFi3-optimized implementation using DSP intrinsics.
- **Important symbols/configuration**:
  - Compiled under `#ifdef PCM_CONVERTER_HIFI3`.
  - SIMD/intrinsics-based converters parallel generic feature set for key formats.
  - Float conversions additionally gated by `XCHAL_HAVE_FP`.
  - Exposes its own `pcm_func_map`/`pcm_func_vc_map` and counts.
- **Dependencies**:
  - Xtensa headers `xt_hifi3.h` and optionally `xt_FP.h`.
  - Same SOF audio stream and IPC frame infrastructure as generic backend.
- **Integration role**:
  - Performance path on supported DSP targets; same dispatch model, faster execution.
- **Risks**:
  - Architecture-specific intrinsics increase portability and verification burden.
  - File contains comment stating `pcm_convert_s24_c32_to_s24_c24_link_gtw` “haven’t implement ... errors”, yet mapping table still references `pcm_convert_s24_c32_to_s24_c24_link_gtw`; this looks inconsistent and should be checked against header/other TU visibility.
  - Rounding/saturation behavior may diverge subtly from generic C backend.
- **Study notes**:
  - Compare output parity with generic implementation for each enabled format pair; especially float and 24-bit edge cases.

## `sources/multimedia/sof/src/audio/pcm_converter/pcm_remap.c`
- **Purpose**: Channel remapping converters with optional format scaling/bit-shift adjustments.
- **Important symbols/configuration**:
  - `chmap` uses 4-bit nibbles per sink channel; `0xF` means mute.
  - Core helpers:
    - `mute_channel_c16/c32`
    - `remap_c16`, `remap_c32_left_shift/right_shift`
    - cross-width helpers `remap_c16_to_c32`, `remap_c32_to_c16`
  - `pcm_remap_func_map[]` + `pcm_remap_func_count` enumerates remap-capable format pairs.
- **Dependencies**:
  - `audio_stream_*` wrap/sample APIs, channel-count query, `SOF_DIV_ROUND_UP`, IPC frame enums.
- **Integration role**:
  - Optional extension (enabled by build flag) for channel routing/reordering and format-aligned scaling in one pass.
- **Risks**:
  - Intentionally commented-out `#if` guards keep all entries compiled to silence “unused” warnings; can expose mappings not desired for a given config unless upstream selection filters them.
  - Shift-based narrowing (`>>`) does not saturate; potential clipping/truncation behavior differences from main converters.
  - `frames = source_samples / num_src_channels` assumes sample count is channel-aligned.
- **Study notes**:
  - Validate `chmap` producer side carefully; malformed maps can mute or misroute channels silently.
  - Good candidate for targeted tests: wrap boundary, odd frame counts, mute path, and each shift variant.

