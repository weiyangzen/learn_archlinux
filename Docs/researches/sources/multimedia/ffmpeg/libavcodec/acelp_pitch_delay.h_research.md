# Research: sources/multimedia/ffmpeg/libavcodec/acelp_pitch_delay.h

Source group: `group-023302-8a1af8d22a38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/acelp_filters.h`
- **Purpose:** Declares shared ACELP filter primitives (interpolation, high-pass, transfer functions, tilt compensation) used by speech codecs like G.729/AMR.
- **Important symbols/config:** `ACELPFContext` function pointers for optimized backends, `ff_acelp_interp_filter[61]`, `ff_acelp_filter_init()`/`_mips()`.
- **Dependencies:** `stdint.h`; implemented elsewhere in `libavcodec`.
- **Integration role:** Core DSP contract layer for ACELP decode/postfilter paths, with arch-specific dispatch.
- **Risks:** Caller must satisfy strict preconditions (history samples, state memory init, sample count assumptions like multiples).
- **Study notes:** Track fixed-point Q-format comments carefully; they encode expected numeric scaling and stability assumptions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/acelp_pitch_delay.c`
- **Purpose:** Implements ACELP gain history updates, fixed-codebook gain decoding, AMR fixed gain update, and pitch lag decoding.
- **Important symbols/config:** `ff_acelp_update_past_gain`, `ff_acelp_decode_gain_code`, `ff_amr_set_fixed_gain`, `ff_decode_pitch_lag`; compile-time `G729_BITEXACT` branch.
- **Dependencies:** `libavutil/common.h`, `ffmath.h`, `float_dsp.h`, `celp_math.h`, `audiodsp.h`.
- **Integration role:** Math-heavy helper used by ACELP-family decoders for excitation gain and pitch reconstruction.
- **Risks:** Mixed fixed/floating paths can diverge bit-exactness; relies on valid predictor history and bounded lag search ranges.
- **Study notes:** The pitch index remapping logic is spec-driven and mode-dependent (`resolution`, `third_as_first`).

## FILE: `sources/multimedia/ffmpeg/libavcodec/acelp_pitch_delay.h`
- **Purpose:** Public API + inline decode helpers for ACELP pitch delay and gain tools.
- **Important symbols/config:** `PITCH_DELAY_MIN/MAX`, inline decode tables/functions for 4/5/6/8/9-bit variants, function declarations for gain and lag decode.
- **Dependencies:** `audiodsp.h`, `stdint.h`.
- **Integration role:** Central header for G.729/AMR pitch/gain decoding routines reused across codec implementations.
- **Risks:** Inline formulas assume codec-specific index semantics; wrong mode wiring yields subtly wrong pitch.
- **Study notes:** Doc comments are unusually detailed and map equations to spec sections; good primary reference for intent.

## FILE: `sources/multimedia/ffmpeg/libavcodec/acelp_vectors.c`
- **Purpose:** Implements ACELP fixed/adaptive codebook vector utilities and lookup tables.
- **Important symbols/config:** Pulse position tables (`ff_fc_*`), decay tables (`ff_pow_*`), `ff_b60_sinc`, vector ops (`ff_acelp_fc_pulse_per_track`, `ff_set_fixed_vector`, AGC/scaling helpers), `ff_acelp_vectors_init`.
- **Dependencies:** `config.h`, `libavutil/common.h`, `float_dsp.h`, `avassert.h`.
- **Integration role:** Shared vector construction/manipulation backend for AMR/G.729 excitation and postfilter stages.
- **Risks:** Sparse vector repeat logic (`no_repeat_mask`, `pitch_lag`) is easy to misuse; fixed-point amplitude constants are codec-tuned.
- **Study notes:** Table provenance notes (spec vs reference-code differences) are critical for interoperability.

## FILE: `sources/multimedia/ffmpeg/libavcodec/acelp_vectors.h`
- **Purpose:** Declares ACELP vector context, sparse fixed-vector structure, tables, and helper APIs.
- **Important symbols/config:** `ACELPVContext`, `AMRFixed`, extern lookup tables and decay/sinc arrays.
- **Dependencies:** `stdint.h`.
- **Integration role:** Interface layer between ACELP decoders and vector math implementations/optimizations.
- **Risks:** Some comments document known spec/reference mismatches; callers must choose correct tables/path per mode.
- **Study notes:** Track-position documentation is useful for validating pulse decoding implementations.

## FILE: `sources/multimedia/ffmpeg/libavcodec/adpcm.c`
- **Purpose:** Large multi-format ADPCM decoder implementation covering many vendor/game/container variants.
- **Important symbols/config:** `ADPCMDecodeContext`, many static nibble-expand functions, `get_nb_samples()`, `adpcm_decode_frame()`, macro-dispatch (`CASE(...)`), `adpcm_flush()`, decoder registrations.
- **Dependencies:** `avcodec`, bit/byte stream readers, `adpcm.h`, `adpcm_data.h`, FFmpeg codec internals.
- **Integration role:** Primary libavcodec decode entrypoint for ADPCM codec IDs; handles init/validation/stateful decode and per-frame output formatting.
- **Risks:** Extremely branchy format-specific logic; easy regression surface for bounds, channel layouts, block alignment, step-index validity, and consumed-byte accounting.
- **Study notes:** Read in three passes: shared expand primitives, sample-count computation, then per-codec decode cases; many cases encode historical quirks and compatibility hacks.

## FILE: `sources/multimedia/ffmpeg/libavcodec/adpcm.h`
- **Purpose:** Shared ADPCM channel state definition and common helper declarations.
- **Important symbols/config:** `ADPCMChannelStatus` (predictor/step/state/history fields), `ff_adpcm_argo_expand_nibble`, `ff_adpcm_ima_qt_expand_nibble`.
- **Dependencies:** `stdint.h`.
- **Integration role:** Common contract used by both encoder and decoder implementations.
- **Risks:** Struct fields are reused differently per codec family; incorrect initialization causes cascading distortion.
- **Study notes:** Map each field to formats that use it (`sample1/sample2/coeff/idelta` for MS-style predictors, etc.).

## FILE: `sources/multimedia/ffmpeg/libavcodec/adpcm_data.c`
- **Purpose:** Defines canonical ADPCM tables used across encode/decode implementations.
- **Important symbols/config:** `ff_adpcm_index_table`, `ff_adpcm_step_table`, MS adaptation tables/coeffs, Yamaha index/diff tables.
- **Dependencies:** `stdint.h`.
- **Integration role:** Central constants backend for nibble expansion/compression and predictor adaptation.
- **Risks:** Any table change alters bitstream compatibility; even small deviations affect decoded waveform.
- **Study notes:** Distinguish truly standard tables from codec-specific alternatives embedded in `adpcm.c`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/adpcm_data.h`
- **Purpose:** Exposes ADPCM table symbols and IMA block size/sample lookup constants.
- **Important symbols/config:** `ff_adpcm_ima_block_sizes`, `ff_adpcm_ima_block_samples`, extern table declarations.
- **Dependencies:** `stdint.h`.
- **Integration role:** Shared include for ADPCM encoders/decoders requiring table access.
- **Risks:** Static arrays define block math for non-4-bit IMA WAV/Xbox paths; mismatch breaks frame-size logic.
- **Study notes:** Cross-check with `get_nb_samples()` and encoder frame/block calculations.

## FILE: `sources/multimedia/ffmpeg/libavcodec/adpcmenc.c`
- **Purpose:** Multi-format ADPCM encoder implementation for a subset of ADPCM codec IDs.
- **Important symbols/config:** `ADPCMEncodeContext`, trellis structures and `adpcm_compress_trellis()`, per-codec `CASE(...)` encode paths, AVOptions (`block_size`), encoder registrations.
- **Dependencies:** `avcodec`, bitstream writers, `adpcm.h`, `adpcm_data.h`, codec internals.
- **Integration role:** Encode counterpart to `adpcm.c`; sets frame/block params, writes headers, compresses PCM to codec-specific ADPCM packets.
- **Risks:** Trellis mode has format restrictions and high complexity; bad block sizing or state handling breaks decoder interoperability.
- **Study notes:** Understand initialization (`frame_size`, `block_align`, extradata) before tracing per-codec encode loops.

## FILE: `sources/multimedia/ffmpeg/libavcodec/adts_header.c`
- **Purpose:** Parses AAC ADTS fixed+variable header fields and fills normalized header info.
- **Important symbols/config:** `ff_adts_header_parse`, `ff_adts_header_parse_buf`, error returns for sync/sample-rate/frame-size.
- **Dependencies:** `adts_header.h`, `adts_parser.h`, `get_bits.h`, `mpeg4audio.h`.
- **Integration role:** Shared low-level ADTS header parser used by parser helpers and other AAC ingestion paths.
- **Risks:** Relies on valid bitstream context and sample-rate index table bounds.
- **Study notes:** Bitrate is derived from frame length and AAC frame count (`rdb+1`), not container metadata.

## FILE: `sources/multimedia/ffmpeg/libavcodec/adts_header.h`
- **Purpose:** Declares ADTS parse API, parse error enum, and `AACADTSHeaderInfo`.
- **Important symbols/config:** `AACParseError`, `AACADTSHeaderInfo`, `ff_adts_header_parse*`, `avpriv_adts_header_parse`.
- **Dependencies:** `adts_parser.h`, `defs.h`.
- **Integration role:** Public-ish interface shared within libavcodec/libavformat parsing code.
- **Risks:** Caller ownership semantics in `avpriv_adts_header_parse` (`*phdr` may be allocated) must be handled correctly.
- **Study notes:** Comments clearly separate return conventions between helper APIs.

## FILE: `sources/multimedia/ffmpeg/libavcodec/adts_parser.c`
- **Purpose:** Thin wrappers around ADTS header parsing for API-facing sample/frame extraction and optional struct allocation.
- **Important symbols/config:** `av_adts_header_parse`, `avpriv_adts_header_parse`; gated by `CONFIG_ADTS_HEADER`.
- **Dependencies:** `libavutil/error.h`, `mem.h`, ADTS header/parser headers.
- **Integration role:** Bridges raw buffer callers to internal bit-level ADTS parser.
- **Risks:** Conditional compilation can return `ENOSYS`; invalid size/input pointers return errors.
- **Study notes:** `av_adts_header_parse` copies into padded temp buffer before bit parsing (safe read semantics).

## FILE: `sources/multimedia/ffmpeg/libavcodec/adts_parser.h`
- **Purpose:** Declares lightweight ADTS parser API and ADTS header byte size constant.
- **Important symbols/config:** `AV_AAC_ADTS_HEADER_SIZE` (=7), `av_adts_header_parse()`.
- **Dependencies:** `stddef.h`, `stdint.h`.
- **Integration role:** Public declaration surface for callers needing quick AAC ADTS sample/frame counts.
- **Risks:** API only parses header-level information, not full AAC payload validity.
- **Study notes:** Use with prevalidated ADTS-aligned input for reliable results.

## FILE: `sources/multimedia/ffmpeg/libavcodec/adx.c`
- **Purpose:** Computes ADX LPC coefficients from cutoff/sample rate for encoder/decoder use.
- **Important symbols/config:** `ff_adx_calculate_coeffs`.
- **Dependencies:** `libavutil/common.h`, `mathematics.h`, `adx.h`.
- **Integration role:** Shared math utility used by ADX encode/decode header handling.
- **Risks:** Floating-point math and rounding determine predictor behavior; consistency matters for compatibility.
- **Study notes:** Coefficients are quantized with caller-provided bit depth (`COEFF_BITS` in ADX paths).

## FILE: `sources/multimedia/ffmpeg/libavcodec/adx.h`
- **Purpose:** Shared ADX codec structures/constants and coefficient helper declaration.
- **Important symbols/config:** `ADXChannelState`, `ADXContext`, `MAX_CHANNELS`, `COEFF_BITS`, `BLOCK_SIZE`, `BLOCK_SAMPLES`.
- **Dependencies:** none beyond standard include context.
- **Integration role:** Core state contract across ADX parser/decoder/encoder modules.
- **Risks:** `MAX_CHANNELS` bounds and block constants are assumed throughout ADX packet math.
- **Study notes:** `ADXContext` tracks both stream header status and per-channel predictor histories.

## FILE: `sources/multimedia/ffmpeg/libavcodec/adx_parser.c`
- **Purpose:** Parser that splits ADX byte stream into frame-aligned blocks for decoder consumption.
- **Important symbols/config:** `ADXParseContext`, `adx_parse`, `ff_adx_parser`.
- **Dependencies:** `parser.h`, `adx.h`, `parser_internal.h`.
- **Integration role:** Upstream packetizer: detects header signature, computes block cadence, sets parser duration (`BLOCK_SAMPLES`).
- **Risks:** Header autodetection uses fixed-field heuristic; malformed streams may delay lock or misframe.
- **Study notes:** Falls back to channel-count-based block splitting when header isn’t seen but context has channels.

## FILE: `sources/multimedia/ffmpeg/libavcodec/adxdec.c`
- **Purpose:** ADX decoder with header parsing, block decode, EOF packet detection, and state flush.
- **Important symbols/config:** `adx_decode_header`, `adx_decode_init`, `adx_decode`, `adx_decode_frame`, `adx_decode_flush`, `ff_adpcm_adx_decoder`.
- **Dependencies:** `avcodec`, `adx.h`, `get_bits.h`, FFmpeg internals.
- **Integration role:** Full decode pipeline for `AV_CODEC_ID_ADPCM_ADX`, producing planar S16 output.
- **Risks:** Strict header checks (signature/format/copyright string); EOF and partial-block handling must remain exact.
- **Study notes:** Supports runtime extradata updates via packet side data (`AV_PKT_DATA_NEW_EXTRADATA`).

## FILE: `sources/multimedia/ffmpeg/libavcodec/adxenc.c`
- **Purpose:** ADX encoder: writes ADX header once, encodes 32-sample blocks per channel, emits EOF packet on flush.
- **Important symbols/config:** `adx_encode`, `adx_encode_header`, `adx_encode_init`, `adx_encode_frame`, `ff_adpcm_adx_encoder`.
- **Dependencies:** `avcodec`, `adx.h`, `put_bits.h`, `bytestream.h`.
- **Integration role:** Encode path for `adpcm_adx`, paired with ADX decoder/parser constants and coefficient logic.
- **Risks:** Limited to <=2 channels; first packet includes header and later packets do not, so muxing order/state matters.
- **Study notes:** Residual scaling is block-adaptive; clipping and coefficient precision directly affect distortion/noise tradeoff.

