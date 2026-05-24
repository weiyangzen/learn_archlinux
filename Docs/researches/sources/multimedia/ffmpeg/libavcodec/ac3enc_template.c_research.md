# Research: sources/multimedia/ffmpeg/libavcodec/ac3enc_template.c

Source group: `group-023301-94e10c697a10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/ac3dec.c`
- **Purpose:** Core AC-3/E-AC-3 decode pipeline shared by float and fixed decoder builds (via inclusion in wrapper C files).
- **Important symbols/config:** `ac3_decode_init/flush/end`, `ac3_decode_frame`, `decode_audio_block`, `parse_frame_header`, coupling/SPX handlers, IMDCT path (`do_imdct`), downmix path (`set_downmix_coeffs`, `ac3_upmix_delay`), `USE_FIXED` and `CONFIG_EAC3_DECODER` conditionals.
- **Dependencies:** `ac3_parser_internal`, `ac3dec_data`, `ac3defs`, `ac3dsp`, `ac3tab`, `AVTX` MDCT, `AVFloatDSP/AVFixedDSP`, `FmtConvert`, channel-layout helpers, CRC.
- **Integration role:** Converts packet bitstream to planar PCM, applies metadata (matrix encoding/downmix info), exposes channel layout/profile/rate to `AVCodecContext`, supports dependent E-AC-3 frame chaining.
- **Risks:** Complex stateful block parsing; strict bitstream assumptions; TODO/unsupported enhanced coupling (`AVERROR_PATCHWELCOME`); many error-concealment branches can hide stream corruption while output continues.
- **Study notes:** Trace top-down: `ac3_decode_frame` → `decode_audio_block` → exponent/bit-allocation/mantissa decode → coefficient scaling/rematrix/downmix → IMDCT/output copy.

## `sources/multimedia/ffmpeg/libavcodec/ac3dec.h`
- **Purpose:** Decoder private context and internal decoder/E-AC-3 helper declarations.
- **Important symbols/config:** `AC3DecodeContext` (all per-frame/block/channel state), `AC3_FRAME_BUFFER_SIZE`, SPX/coupling/AHT fields, downmix/drc controls, function prototypes for E-AC-3 helpers.
- **Dependencies:** `ac3.h`, `ac3dsp.h`, `ac3defs.h`, `get_bits`, DSP/tx/lfg/channel-layout types.
- **Integration role:** Shared contract between generic decode logic (`ac3dec.c`) and build-specific wrappers (`ac3dec_float.c`, `ac3dec_fixed.c` + `eac3dec.c`).
- **Risks:** Large mutable state struct; flush correctness depends on field ordering comment (“frame_type must be first flushable field”).
- **Study notes:** Map struct fields to `decode_audio_block` stages (syntax flags, exponent, bit allocation, transform/output).

## `sources/multimedia/ffmpeg/libavcodec/ac3dec_data.c`
- **Purpose:** Runtime/static tables for AC-3 mantissa ungroupping/dequantization and E-AC-3 helper tables.
- **Important symbols/config:** `ff_ac3_init_static()` (thread-once), `ff_ac3_bap{1,2,4}_mantissas`, `ff_ac3_ungroup_3_in_7_bits_tab`, `ff_ac3_quantization_tab`, default downmix/SPX tables, LFE gain levels.
- **Dependencies:** `ac3dec_data.h`, `ff_thread_once`.
- **Integration role:** Supplies lookup data used directly in decode mantissa/exponent paths.
- **Risks:** Initialization order/thread-safety is critical; table correctness directly impacts decode fidelity.
- **Study notes:** Compare generated tables with spec formulas in comments (good verification anchor).

## `sources/multimedia/ffmpeg/libavcodec/ac3dec_data.h`
- **Purpose:** Public internal declarations for decoder-side AC-3 tables/init.
- **Important symbols/config:** Externs for grouped mantissa/dequant tables and `ff_ac3_init_static`.
- **Dependencies:** `attributes_internal.h` visibility macros.
- **Integration role:** Shared table API between `ac3dec.c` and table implementation.
- **Risks:** Mismatch between declarations and generated sizes would be catastrophic but easy to catch at compile/link time.
- **Study notes:** Treat as table index contract doc.

## `sources/multimedia/ffmpeg/libavcodec/ac3dec_fixed.c`
- **Purpose:** Fixed-point AC-3 decoder build entry; provides fixed-only helpers and registers `ac3_fixed`.
- **Important symbols/config:** `USE_FIXED=1`, `IMDCT_TYPE AV_TX_INT32_MDCT`, `scale_coefs`, `ac3_downmix_c_fixed16`, `ff_ac3_fixed_decoder`.
- **Dependencies:** Includes `ac3dec.c` and optional `eac3dec.c`; uses fixed DSP and codec option table.
- **Integration role:** Concrete codec object exposing S16P decode path while reusing common logic.
- **Risks:** Integer scaling/rounding overflow sensitivity; duplicate-include pattern relies on compile-time macros.
- **Study notes:** Compare with float wrapper to understand compile-time specialization strategy.

## `sources/multimedia/ffmpeg/libavcodec/ac3dec_float.c`
- **Purpose:** Float AC-3/E-AC-3 decoder build entry and codec registration.
- **Important symbols/config:** `IMDCT_TYPE AV_TX_FLOAT_MDCT`, options include export-only downmix metadata (`dmix_mode`, mix levels), `ff_ac3_decoder`, `ff_eac3_decoder`.
- **Dependencies:** Includes common `ac3dec.c` (+ `eac3dec.c` if enabled), profiles table.
- **Integration role:** Main FLTP decoder path; exposes both `ac3` and (optionally) `eac3` codec IDs.
- **Risks:** Option surface is broader than fixed path; behavior differences between fixed/float can affect bitexact expectations.
- **Study notes:** Inspect option flags (`EXPORT`, `PAR`) to see what is user-settable vs read-only metadata.

## `sources/multimedia/ffmpeg/libavcodec/ac3defs.h`
- **Purpose:** Canonical AC-3/E-AC-3 constants and enums.
- **Important symbols/config:** channel/coef/frame limits, gain constants, exponent strategy values, channel mode enums, downmix/Dolby metadata enums, `EAC3FrameType`.
- **Dependencies:** math constants (`M_SQRT2`, etc.) and shared inclusion across encoder/decoder.
- **Integration role:** Semantic backbone for parser/decoder/encoder consistency.
- **Risks:** Any change propagates broadly; enum value drift would break bitstream interoperability.
- **Study notes:** Keep this open while reading parser/encode/decode bitfield handling.

## `sources/multimedia/ffmpeg/libavcodec/ac3dsp.c`
- **Purpose:** Portable AC-3 DSP primitives plus runtime dispatch to arch-optimized implementations.
- **Important symbols/config:** exponent min, float↔fixed24 conversion, bit-allocation BAP calc, mantissa bit counting, sum-square butterfly, downmix (generic + symmetric fast paths), `ff_ac3dsp_init`.
- **Dependencies:** `ac3tab` band maps/tables, arch init hooks (`x86/arm/aarch64/mips/riscv`).
- **Integration role:** Shared low-level compute kernel for both encoder and decoder.
- **Risks:** Performance-sensitive hot paths; fixed/float downmix symmetry detection uses pointer-cast comparisons that assume layout/ABI behavior.
- **Study notes:** Follow function pointers in `AC3DSPContext` to see where encoder/decoder swap optimized kernels.

## `sources/multimedia/ffmpeg/libavcodec/ac3dsp.h`
- **Purpose:** Interface for AC-3 DSP function table and downmix entry points.
- **Important symbols/config:** `AC3DSPContext` callbacks, `ff_ac3_bap_bits`, init functions per-arch, `ff_ac3dsp_downmix(_fixed)`.
- **Dependencies:** stdint/stddef.
- **Integration role:** Contract layer between codec logic and scalar/SIMD DSP backends.
- **Risks:** Callback preconditions (alignment/length constraints) must hold; violations can break SIMD implementations.
- **Study notes:** Good place to understand expected buffer alignment and block sizing assumptions.

## `sources/multimedia/ffmpeg/libavcodec/ac3enc.c`
- **Purpose:** Main AC-3/E-AC-3 encoder core: option validation, metadata handling, exponent/bit allocation, quantization, bitstream writing, init/close.
- **Important symbols/config:** `ff_ac3_enc_options`, `AC3EncOptions` handling, `ff_ac3_encode_init/frame/close`, `ac3_validate_metadata`, coupling/rematrix/exponent/bit-allocation pipeline, CRC generation, bandwidth/coupling lookup tables.
- **Dependencies:** `ac3enc.h`, `ac3dsp`, `ac3tab`, `eac3enc`, `audiodsp`, `me_cmp`, `put_bits`, CRC.
- **Integration role:** Format-authoritative writer for AC-3 frame syntax; shared by float/fixed front-ends.
- **Risks:** Very stateful; bitrate-fit search can fail for constrained settings; many metadata constraints produce runtime errors; correctness depends on multiple lookup tables and per-block reuse logic.
- **Study notes:** Trace encode order in `ff_ac3_encode_frame`: MDCT/coupling/rematrix → exponent processing → bit allocation search → grouped exponents/mantissas → header+blocks+CRC write.

## `sources/multimedia/ffmpeg/libavcodec/ac3enc.h`
- **Purpose:** Shared encoder context/types/macros for AC-3 and E-AC-3 encoders.
- **Important symbols/config:** `AC3EncodeContext`, `AC3Block`, option constants, float/fixed type abstraction (`AC3ENC_FLOAT`, `CoefType`), function pointer hooks.
- **Dependencies:** DSP, TX, AVCodec, AC-3 defs/tables.
- **Integration role:** Common data model across `ac3enc.c`, fixed/float wrappers, and template implementation.
- **Risks:** High coupling of many arrays/pointers; buffer layout assumptions are nontrivial.
- **Study notes:** Understand memory layout fields (`*_buffer` + per-block pointers) before modifying encode internals.

## `sources/multimedia/ffmpeg/libavcodec/ac3enc_fixed.c`
- **Purpose:** Fixed-point encoder frontend and specialization glue.
- **Important symbols/config:** `AC3ENC_FLOAT 0`, fixed `clip_coefficients`, fixed `calc_cpl_coord`, fixed MDCT init (`AV_TX_INT32_MDCT`), `ff_ac3_fixed_encoder`.
- **Dependencies:** Includes `ac3enc_template.c`; uses fixed DSP allocation and kbd window quantization.
- **Integration role:** Binds generic encoder core to S32P fixed encode path.
- **Risks:** Fixed arithmetic saturation/precision behavior can diverge from float path.
- **Study notes:** Compare `calc_cpl_coord` and MDCT scaling vs float variant for quality/perf tradeoffs.

## `sources/multimedia/ffmpeg/libavcodec/ac3enc_float.c`
- **Purpose:** Float encoder frontend and specialization glue.
- **Important symbols/config:** `AC3ENC_FLOAT 1`, `scale_coefficients` (float→fixed24), float `calc_cpl_coord`, float MDCT init scale, `ff_ac3_encoder`.
- **Dependencies:** Includes `ac3enc_template.c`; allocates float DSP context.
- **Integration role:** Primary FLTP encode path while still using fixed-domain exponent/bit-allocation logic.
- **Risks:** Mixed float/fixed pipeline requires careful scaling consistency.
- **Study notes:** Key bridge is `scale_coefficients`; inspect if changing quantizer behavior.

## `sources/multimedia/ffmpeg/libavcodec/ac3enc_template.c`
- **Purpose:** Shared float/fixed encode-frame signal-processing template (MDCT, coupling analysis, rematrix strategy).
- **Important symbols/config:** `RENAME` macro indirection, `apply_mdct`, `apply_channel_coupling`, `compute_rematrixing_strategy`, `encode_frame`.
- **Dependencies:** `ac3enc.h`, `eac3enc.h`, build-time `AC3ENC_FLOAT`.
- **Integration role:** Removes duplication across fixed/float by parameterizing type/math hooks.
- **Risks:** Template complexity plus macro indirection makes maintenance/debugging harder; coupling coordinate reuse thresholds are path-dependent.
- **Study notes:** Read with fixed/float wrapper implementations side-by-side to resolve macro-expanded behavior.

## `sources/multimedia/ffmpeg/libavcodec/ac3tab.c`
- **Purpose:** Spec-derived static AC-3/E-AC-3 tables for rates, layouts, rematrix bands, BAP and bit-allocation parameters.
- **Important symbols/config:** frame-size/rate/bitrate tables, channel maps, rematrix/coupling defaults, BAP tables, gain levels, custom E-AC-3 channel map locations.
- **Dependencies:** `ac3tab.h`, channel-layout constants.
- **Integration role:** Central data source for parser, decoder, encoder decisions.
- **Risks:** Table corruption or mismatched indices causes systemic format breakage.
- **Study notes:** Correlate table use-sites in `ac3dec.c` and `ac3enc.c` to understand format constraints quickly.

## `sources/multimedia/ffmpeg/libavcodec/ac3tab.h`
- **Purpose:** Public internal declarations for AC-3 static tables and common channel-map macro.
- **Important symbols/config:** extern table declarations, `COMMON_CHANNEL_MAP`.
- **Dependencies:** `ac3defs.h`, visibility macros.
- **Integration role:** Shared include for all AC-3 parser/encoder/decoder units.
- **Risks:** Macro-based channel maps can be opaque and error-prone when reused.
- **Study notes:** Use as quick index of all AC-3 table assets and dimensions.

## `sources/multimedia/ffmpeg/libavcodec/acelp_filters.c`
- **Purpose:** Generic ACELP filter/interpolation/high-pass helper functions (not AC-3 specific despite folder adjacency).
- **Important symbols/config:** `ff_acelp_interp_filter`, `ff_acelp_interpolate(_f)`, `ff_acelp_high_pass_filter`, order-2 transfer function, tilt compensation, `ff_acelp_filter_init`.
- **Dependencies:** `acelp_filters.h`, optional MIPS FPU init, avutil clipping/logging/assert.
- **Integration role:** Utility DSP for ACELP-based codecs elsewhere in libavcodec.
- **Risks:** Fixed-point interpolate/high-pass paths can clip/overflow; warning logs indicate numerical edge conditions.
- **Study notes:** Treat as separate subsystem from AC-3 files in this work item.

