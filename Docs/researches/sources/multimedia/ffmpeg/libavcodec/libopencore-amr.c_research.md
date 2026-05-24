# Research: sources/multimedia/ffmpeg/libavcodec/libopencore-amr.c

Source group: `group-023349-1f63b695d636`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/libfdk-aacenc.c`
- **Purpose:** FFmpeg audio encoder wrapper around Fraunhofer FDK AAC (`libfdk_aac`) for AAC LC/HE/HEv2/LD/ELD with ADTS/RAW/LATM transport.
- **Important symbols/config:** `AACContext`; AVOptions (`afterburner`, `eld_sbr`, `eld_v2`, `signaling`, `latm`, `header_period`, `vbr`, DRC/metadata fields, `frame_length`); version gates via `FDKENC_VER_AT_LEAST`.
- **Dependencies/integration:** Uses FDK APIs (`aacEncOpen`, `aacEncoder_SetParam`, `aacEncEncode`, `aacEncInfo`) plus FFmpeg `AudioFrameQueue` for PTS/duration and skip-sample side data.
- **Risks:** Many parameter combinations are library/version dependent (notably VBR and ELDv2); channel-layout mapping has multiple conditional branches; padding/skip-sample overflow checks are critical.
- **Study notes:** Trace init path first (AOT/channel mode/bitrate/transmux/metadata), then encode path and flush behavior; confirm extradata/global-header behavior and LATM signaling choices.

### `sources/multimedia/ffmpeg/libavcodec/libgsmdec.c`
- **Purpose:** Decoder wrappers for `libgsm` (`GSM` and Microsoft `GSM_MS` variant).
- **Important symbols/config:** `LibGSMDecodeContext`; `libgsm_decode_init/frame/flush`; `GSM_OPT_WAV49` for MS variant.
- **Dependencies/integration:** Uses `gsm_create/destroy/decode/option`; FFmpeg sets mono/8k/S16 and block/frame sizes.
- **Risks:** Minimal validation beyond block size; decode failure returns `-1` directly (non-standard FFmpeg error mapping).
- **Study notes:** Verify block/frame constants from `gsm.h` and how WAV49 frame packing is handled per iteration.

### `sources/multimedia/ffmpeg/libavcodec/libgsmenc.c`
- **Purpose:** Encoder wrappers for `libgsm` (`GSM` and `GSM_MS`).
- **Important symbols/config:** `libgsm_encode_init/frame`; strict checks for 8 kHz and expected bitrates (13000/13200).
- **Dependencies/integration:** Uses `gsm_create`, `gsm_encode`, optional `GSM_OPT_WAV49`; FFmpeg mono S16 input and fixed block sizes.
- **Risks:** Uses `avctx->priv_data` directly as GSM state (works but less explicit than typed context); strict compliance may reject common nonconforming streams.
- **Study notes:** Compare with decoder behavior for MS variant (two 160-sample chunks packed into one frame).

### `sources/multimedia/ffmpeg/libavcodec/libilbc.c`
- **Purpose:** Combined iLBC decoder and encoder wrapper for libilbc/WebRTC iLBC fixed-point API.
- **Important symbols/config:** `get_mode()` infers 20/30 ms from `block_align`/bitrate; decoder option `enhance`; encoder option `mode`.
- **Dependencies/integration:** Calls `WebRtcIlbcfix_InitDecode/DecodeImpl` and `InitEncode/EncodeImpl`; mono 8k S16 only.
- **Risks:** Mode inference can be ambiguous if container metadata is weak; hard constraints (mono/8k) reject many inputs; wrapper name typo (`"libbilbc"`) on encoder looks suspicious.
- **Study notes:** Validate mode selection precedence and ensure packet sizing aligns with `no_of_bytes` in both directions.

### `sources/multimedia/ffmpeg/libavcodec/libjxl.c`
- **Purpose:** Shared JPEG XL helpers for encoder/decoder.
- **Important symbols/config:** `ff_libjxl_get_threadcount()` mapping FFmpeg threads to libjxl runner semantics; memory manager wrappers using `av_malloc/av_free`.
- **Dependencies/integration:** Consumed by `libjxldec.c` and `libjxlenc.c`.
- **Risks:** Threadcount semantic (`1 -> 0`) is non-obvious but intentional for libjxl API.
- **Study notes:** Use as baseline when debugging allocation/thread behavior in both JXL paths.

### `sources/multimedia/ffmpeg/libavcodec/libjxl.h`
- **Purpose:** Public internal header for shared libjxl helpers.
- **Important symbols/config:** Declares `ff_libjxl_get_threadcount` and `ff_libjxl_init_memory_manager`.
- **Dependencies/integration:** Includes `jxl/memory_manager.h` and `jxl/version.h`; included by encoder/decoder wrappers.
- **Risks:** None substantial; small API surface.
- **Study notes:** Useful to locate cross-file contracts for JXL support code.

### `sources/multimedia/ffmpeg/libavcodec/libjxldec.c`
- **Purpose:** Full libjxl-based JPEG XL decoder, including animation, ICC, EXIF box parsing, and colorspace negotiation.
- **Important symbols/config:** `LibJxlDecodeContext`; event-driven `libjxl_receive_frame()` handling `JXL_DEC_*` events; `libjxl_color_encoding_event()`.
- **Dependencies/integration:** Uses `JxlDecoder` + thread runner, FFmpeg side-data APIs (ICC/EXIF), color metadata mapping to `AVColor*`.
- **Risks:** Complex state machine; partial-input handling and box-buffer reallocation paths are easy failure points; color fallback logic has many branches.
- **Study notes:** Read by event order (`BASIC_INFO -> COLOR_ENCODING -> BUFFER -> FRAME/FULL_IMAGE -> SUCCESS/BOX`), then inspect frame finalization/reset behavior.

### `sources/multimedia/ffmpeg/libavcodec/libjxlenc.c`
- **Purpose:** libjxl JPEG XL still-image and animation encoder.
- **Important symbols/config:** `LibJxlEncodeContext`; options `effort`, `distance`, `modular`, `xyb`; `quality_to_distance()` qscale fallback; animation buffering logic.
- **Dependencies/integration:** Uses JXL encoder/frame settings, ICC/EXIF handling, orientation matrix conversion, FFmpeg frame/side-data APIs.
- **Risks:** Animation duration derivation depends on PTS continuity; repeated realloc output loop can grow large; color assumptions/warnings when metadata unspecified.
- **Study notes:** Separate study of still path (`libjxl_encode_frame`) vs animated receive-packet path (`libjxl_anim_encode_frame`) is recommended.

### `sources/multimedia/ffmpeg/libavcodec/libkvazaar.c`
- **Purpose:** HEVC encoder wrapper around `libkvazaar`.
- **Important symbols/config:** `LibkvazaarContext`; AVOption `kvazaar-params`; strict dimension multiple-of-8 check.
- **Dependencies/integration:** Maps AVCodec fields into `kvz_config`; pulls headers into `extradata` for global-header mode; copies frame planes to `kvz_picture`.
- **Risks:** Only `AV_PIX_FMT_YUV420P` supported; per-frame picture copy overhead; failure paths rely on external API correctness.
- **Study notes:** Validate how `kvazaar-params` overrides defaults and how keyframe/slice type are propagated into packet flags/stats.

### `sources/multimedia/ffmpeg/libavcodec/liblc3dec.c`
- **Purpose:** LC3 decoder wrapper (up to stereo) using `lc3_hr_*`/`lc3_decode`.
- **Important symbols/config:** `LibLC3DecContext`; parses 6-byte extradata (`frame_us`, EP mode, HR mode); output float planar/interleaved.
- **Dependencies/integration:** Requires `liblc3`; uses FFmpeg buffer allocation and channel layout from stream.
- **Risks:** Hard channel cap (`2`); rejects nonzero error-protection mode; relies on packet byte splitting across channels.
- **Study notes:** Track extradata format compatibility with encoder (`liblc3enc.c`) and ensure duration trimming logic (`FFMIN(nb_samples, avpkt->duration)`) fits caller expectations.

### `sources/multimedia/ffmpeg/libavcodec/liblc3enc.c`
- **Purpose:** LC3 encoder wrapper with frame-duration and HR-mode options.
- **Important symbols/config:** `LibLC3EncContext`; options `frame_duration` (2.5/5/7.5/10 ms) and `high_resolution`; extradata writer (6 bytes).
- **Dependencies/integration:** Uses `lc3_hr_frame_block_bytes`, `lc3_hr_resolve_bitrate`, `lc3_hr_setup_encoder`, `lc3_encode`.
- **Risks:** Channel cap 2; bitrate may be auto-adjusted; flush logic relies on `remaining_samples`/padding calculations.
- **Study notes:** Pair with decoder to confirm extradata semantics and HR constraints (e.g., 7.5 ms HR disallowed).

### `sources/multimedia/ffmpeg/libavcodec/libmp3lame.c`
- **Purpose:** MP3 encoder wrapper around LAME with CBR/ABR/VBR support and timestamp/padding accounting.
- **Important symbols/config:** `LAMEContext`; options `reservoir`, `joint_stereo`, `abr`, `copyright`, `original`; internal rolling output buffer.
- **Dependencies/integration:** LAME API + FFmpeg `AudioFrameQueue`; parses generated MP3 headers to frame-split LAME output into packets.
- **Risks:** Buffer-growth strategy and frame-header parsing are sensitive; FLTP path requires strict plane padding; flush behavior tied to queued frames.
- **Study notes:** Understand why encoded bytes are buffered then packetized by parsed MP3 frame size instead of one call per packet.

### `sources/multimedia/ffmpeg/libavcodec/libmpeghdec.c`
- **Purpose:** Decoder wrapper for Fraunhofer MPEG-H 3D Audio (`libmpeghdec`).
- **Important symbols/config:** `MPEGH3DADecContext`; CICP layout mapping helper; fixed S32 output, default 48k sample rate.
- **Dependencies/integration:** External `mpeghdecoder_*` API; optional config via `extradata`; FFmpeg channel layout/timebase/frame APIs.
- **Risks:** Supports only mapped layouts; large fixed internal output buffer; error handling depends on vendor return codes.
- **Study notes:** Verify channel-layout-to-CICP table coverage and semantics, especially custom 7.2.3/5.1.6/7.1.6 masks.

### `sources/multimedia/ffmpeg/libavcodec/liboapvenc.c`
- **Purpose:** APV (Advanced Professional Video) encoder wrapper using `liboapv`.
- **Important symbols/config:** `ApvEncContext`; options `preset`, `qp`, `oapv-params`; single-frame AU assumptions (`MAX_NUM_FRMS=1`).
- **Dependencies/integration:** Uses `oapve_*` for encode/config and `oapvm_*` metadata handler; allocates custom `oapv_imgb_t` image buffers and copies AVFrame data.
- **Risks:** Strong assumptions (one frame per access unit, fixed dimensions/format); very large static bitstream buffer (128 MB); assert-based unknown pixfmt handling.
- **Study notes:** Focus on `get_conf()` precedence (AVCodecContext then custom dict params) and AU header stripping logic before packet output.

### `sources/multimedia/ffmpeg/libavcodec/libopencore-amr.c`
- **Purpose:** OpenCORE AMR wrappers: AMR-NB decode/encode and AMR-WB decode.
- **Important symbols/config:** `amr_decode_fix_avctx`; NB encoder option `dtx`; NB bitrate-to-mode mapping helper `get_bitrate_mode`.
- **Dependencies/integration:** Uses OpenCORE interfaces (`Decoder_Interface_*`, `Encoder_Interface_*`, `D_IF_*`) and `AudioFrameQueue` for NB encode timestamps.
- **Risks:** Narrow support (mono, fixed sample rates); partial frame/flush handling in NB encoder can be tricky; block-size tables must stay accurate.
- **Study notes:** Compare NB/WB packet-size derivation and how first TOC byte drives mode/length parsing.

### `sources/multimedia/ffmpeg/libavcodec/libopenh264.c`
- **Purpose:** Shared OpenH264 logging bridge utilities.
- **Important symbols/config:** `libopenh264_to_ffmpeg_log_level`; `ff_libopenh264_trace_callback`.
- **Dependencies/integration:** Used by both OpenH264 encoder and decoder to route library logs into `av_log`.
- **Risks:** Log verbosity mapping differences may hide/overexpose details.
- **Study notes:** Check this first when diagnosing missing OpenH264 diagnostics.

### `sources/multimedia/ffmpeg/libavcodec/libopenh264.h`
- **Purpose:** Shared OpenH264 helper declarations and version macro.
- **Important symbols/config:** `OPENH264_VER_AT_LEAST` and callback prototype.
- **Dependencies/integration:** Included by `libopenh264dec.c` and `libopenh264enc.c`.
- **Risks:** Version macro governs many compile-time feature branches.
- **Study notes:** Useful map for conditional code paths by OpenH264 version.

### `sources/multimedia/ffmpeg/libavcodec/libopenh264dec.c`
- **Purpose:** H.264 decoder wrapper using OpenH264.
- **Important symbols/config:** `SVCContext`; init sets trace callback; decode uses `DecodeFrameNoDelay` when available; flush path for newer versions.
- **Dependencies/integration:** OpenH264 decoder API + FFmpeg copy-out to user buffer (`av_image_copy2`), profile/level querying on newer builds.
- **Risks:** Decoder output always copied (no direct buffer decode); behavior differs by OpenH264 version; packetless flush unsupported on older versions.
- **Study notes:** Inspect version guards (`1.4`, `1.7`, `1.9`) to understand runtime differences.

### `sources/multimedia/ffmpeg/libavcodec/libopenh264enc.c`
- **Purpose:** H.264 encoder wrapper for OpenH264 with extensive AVOptions.
- **Important symbols/config:** `SVCContext`; options for `profile`, `rc_mode`, `max_nal_size`, `allow_skip_frames`, `coder`, loopfilter; slice-mode logic.
- **Dependencies/integration:** Maps AVCodec settings into `SEncParamExt`; handles global-header SPS/PPS extraction; emits CPB side data.
- **Risks:** Many option interdependencies (slices vs max_nal_size, profile vs coder); defaults vary by OpenH264 version; skipped-frame behavior affects output cadence.
- **Study notes:** Review initialization mapping carefully, especially profile/cabac/cavlc fallback and SAR/color signaling branches.

### `sources/multimedia/ffmpeg/libavcodec/libopenjpegenc.c`
- **Purpose:** JPEG 2000 encoder wrapper via OpenJPEG.
- **Important symbols/config:** `LibOpenJPEGContext`; options for codec `format`, `profile`, `cinema_mode`, progression order, resolution levels, irreversible transform.
- **Dependencies/integration:** Creates `opj_image_t`, copies many FFmpeg pixel formats into OpenJPEG component buffers, writes codestream through custom stream callbacks into `AVPacket`.
- **Risks:** Very large format surface and manual copy logic (packed/unpacked/bit-depth variants) increases bug risk; packet growth callbacks must avoid overflow.
- **Study notes:** Understand `mj2_create_image` + per-format copy helpers first; then study cinema/profile conflict handling and stream writer growth logic.

### `sources/multimedia/ffmpeg/libavcodec/libopus.c`
- **Purpose:** Common Opus error-code translation helper.
- **Important symbols/config:** `ff_opus_error_to_averror`.
- **Dependencies/integration:** Consumed by Opus decoder/encoder wrappers to normalize return codes.
- **Risks:** Some mappings are coarse (`AVERROR_UNKNOWN`) for multiple Opus errors.
- **Study notes:** Good reference when interpreting upstream Opus failures in FFmpeg logs.

### `sources/multimedia/ffmpeg/libavcodec/libopus.h`
- **Purpose:** Header exposing common Opus helper(s).
- **Important symbols/config:** Prototype for `ff_opus_error_to_averror`.
- **Dependencies/integration:** Included by libopus codec wrappers.
- **Risks:** None significant.
- **Study notes:** Tiny contract file; mainly for shared error handling.

### `sources/multimedia/ffmpeg/libavcodec/libopusdec.c`
- **Purpose:** Opus decoder wrapper using `opus_multistream`.
- **Important symbols/config:** `libopus_context`; parses OpusHead-like extradata (`pre_skip`, gain, mapping), optional phase inversion toggle, fixed 48k decode.
- **Dependencies/integration:** libopus/libopus_multistream APIs; FFmpeg channel layout mapping (including Vorbis-order remap), skip-samples handling on flush.
- **Risks:** Missing/short extradata fallback logic may mask malformed streams; mapping complexity for >2 channels; gain behavior differs if `OPUS_SET_GAIN` absent.
- **Study notes:** Follow init parsing carefully (channel map/mapping table), then decode path (`MAX_FRAME_SIZE`) and flush reset semantics (`OPUS_RESET_STATE` + `skip_samples`).

