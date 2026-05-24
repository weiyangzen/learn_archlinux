# Research: sources/multimedia/ffmpeg/libavcodec/metasound_twinvq_data.h

Source group: `group-023354-0609881c3258`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/mediacodecdec_common.h`
- **Purpose:** Shared decoder-side MediaCodec context/types and function contracts for Android decode wrappers.
- **Important symbols/config:** `MediaCodecDecContext` (codec instance, format, surface, dimensions/crop/stride, state flags like `started/draining/flushing/eos`, atomic `refcount/hw_buffer_count/serial`, `delay_flush`, `use_ndk_codec`), `MediaCodecBuffer` (output buffer bookkeeping with `released` atomic + `serial`).
- **Dependencies:** FFmpeg core (`AVCodecContext`, `AVFrame`, pixel formats), Android wrapper abstraction (`mediacodec_wrapper.h`), atomics.
- **Integration role:** Common interface used by concrete MediaCodec decoders via `ff_mediacodec_dec_init/send/receive/flush/close`.
- **Risks/study notes:** Concurrency/lifetime correctness is central (atomics + serials + flush races); crop/stride/display fields imply nontrivial output mapping handling.

### `sources/multimedia/ffmpeg/libavcodec/mediacodecenc.c`
- **Purpose:** Android MediaCodec video encoder implementation for H.264/HEVC/VP8/VP9/MPEG4/AV1.
- **Important symbols/config:** `MediaCodecEncContext`; sync vs async mode (`ndk_async`, FIFO + cond/mutex callbacks), bitrate/QP/level/profile options, `pts_as_dts`, `operating_rate`, optional BSF chain (`h264_metadata`/`hevc_metadata`/`extract_extradata`), `AV_PIX_FMT_MEDIACODEC` surface path vs CPU buffer path.
- **Dependencies:** MediaCodec wrapper API, AVBSF, FFmpeg encode core, hwcontext mediacodec, JNI detection.
- **Integration role:** Registers multiple `FFCodec` encoder entries via macros, with AVOptions per codec profile/level.
- **Risks/study notes:**  
  - Async callback state (`encode_status`, FIFOs) must avoid deadlocks/races.  
  - Width/height alignment/cropping workarounds are device-compatibility critical.  
  - Extradata generation path is limited (not reliable in async/global-header cases).  
  - DTS/PTS behavior with B-frames is explicitly fragile and policy-driven.

### `sources/multimedia/ffmpeg/libavcodec/metasound.c`
- **Purpose:** Voxware MetaSound decoder built on TwinVQ infrastructure.
- **Important symbols/config:** `metasound_read_bitstream`, `decode_ppc`, `dec_bark_env`, `codec_props` tag→(bitrate/channels/rate) map, `metasound_decode_init` mode selection (`metasound_mode*` tables).
- **Dependencies:** TwinVQ core (`twinvq.h` APIs, frame decode path), `metasound_data.h`, bitreader.
- **Integration role:** Adapts MetaSound bitstream syntax and mode tables into generic TwinVQ decode pipeline (`ff_twinvq_decode_*`).
- **Risks/study notes:** Strict reliance on valid extradata tag and exact mode tuple matching; unsupported tuple returns `ENOSYS`. Bit parsing has many nested fields and is error-prone on malformed input.

### `sources/multimedia/ffmpeg/libavcodec/metasound_twinvq_data.h`
- **Purpose:** Large static MetaSound/TwinVQ data tables (mainly LSP/codebook-like float arrays).
- **Important symbols/config:** `ff_metasound_lsp8`, `ff_metasound_lsp11`, `ff_metasound_lsp16`, `ff_metasound_lsp22`, `ff_metasound_lsp44`.
- **Dependencies:** Included by MetaSound/TwinVQ data plumbing (`twinvq.h` context).
- **Integration role:** Supplies codec constants used by mode definitions and spectral reconstruction.
- **Risks/study notes:** Data integrity is critical; changes are high-risk and hard to validate by inspection. Large static footprint.

### `sources/multimedia/ffmpeg/libavcodec/mf_utils.c`
- **Purpose:** Media Foundation utility layer for attribute helpers, GUID/pix/sample format mapping, diagnostics, and MFT instantiation.
- **Important symbols/config:** `ff_MFGet/SetAttributeSize`, `ff_hr_str_buf`, `ff_create_memory_sample`, `ff_media_type_to_{sample,pix}_fmt`, `ff_guid_str_buf`, `ff_attributes_dump`, `ff_instantiate_mf`, COM/MF init/shutdown helpers.
- **Dependencies:** Windows COM + Media Foundation interfaces, FFmpeg logging/format enums.
- **Integration role:** Shared backend utilities for MF codecs (notably encoder path in `mfenc.c`).
- **Risks/study notes:** COM apartment requirements (`COINIT_MULTITHREADED`) and init/shutdown pairing are critical; subtype/pixfmt mapping is intentionally limited and may reject formats silently (`*_NONE`).

### `sources/multimedia/ffmpeg/libavcodec/mf_utils.h`
- **Purpose:** MF utility declarations plus portability shims for MSVC/MinGW/UWP header gaps.
- **Important symbols/config:** `MFFunctions` dynamic function table, many `DEFINE_GUID` fallbacks (`ff_CODECAPI_*`, `ff_MFVideoFormat_*`), enum backfills (`ff_eAVEncCommonRateControlMode`, etc.), helper macros (`FF_VARIANT_VALUE`, `ff_hr_str`, `ff_guid_str`).
- **Dependencies:** Windows/MF headers (`mfapi`, `mftransform`, `codecapi`/`dshow` variants), FFmpeg codec enums.
- **Integration role:** Compatibility contract consumed by `mf_utils.c` and `mfenc.c`.
- **Risks/study notes:** Cross-toolchain behavior is the main risk area (header conflicts, missing SDK definitions, UWP limitations).

### `sources/multimedia/ffmpeg/libavcodec/mfenc.c`
- **Purpose:** Media Foundation audio/video encoder wrapper (AAC/AC3/MP3 + H264/HEVC/AV1).
- **Important symbols/config:** `MFContext`, async event handling (`IMFMediaEventGenerator`), sample conversion paths (software + D3D11 textures), type negotiation (`mf_choose_input_type` / `mf_choose_output_type`), ICodecAPI option wiring (`rate_control`, `scenario`, `quality`, `hw_encoding`).
- **Dependencies:** `mf_utils`, COM/MF transform APIs, optional D3D11 HW frames (`AV_PIX_FMT_D3D11`).
- **Integration role:** Registers MF-backed encoders and bridges FFmpeg frames/packets to `IMFTransform` input/output.
- **Risks/study notes:**  
  - Async/hardware mode has stricter state sequencing and event-driven behavior.  
  - Output extradata availability is codec/vendor-dependent and heuristic (poll/sleep logic).  
  - Negotiation/order of setting types and codecapi values is fragile and MFT-specific.  
  - Dynamic DLL loading (`mfplat.dll`) must succeed at runtime (especially Windows N).

### `sources/multimedia/ffmpeg/libavcodec/microdvddec.c`
- **Purpose:** MicroDVD subtitle decoder converting inline MicroDVD styling/position tags to ASS.
- **Important symbols/config:** Tag model (`microdvd_tag`), persistent tag states, style mapping (`MICRODVD_STYLES`→ASS `\i/\b/\u/\s`), parsing functions (`microdvd_load_tags`, open/close tag emission), init from extradata defaults.
- **Dependencies:** ASS helper (`ass.h`), FFmpeg subtitle decode framework, string/parse helpers.
- **Integration role:** Produces ASS subtitle rectangles (`ff_ass_add_rect`) and ASS header (`ff_ass_subtitle_header`).
- **Risks/study notes:** Unknown/malformed tags degrade to literal text; charset tag parsed but not applied; persistent style interactions are subtle.

### `sources/multimedia/ffmpeg/libavcodec/midivid.c`
- **Purpose:** MidiVid VQ video decoder (`AV_CODEC_ID_MVDV`) with optional LZSS-like pre-decompression.
- **Important symbols/config:** `MidiVidContext` (`uncompressed`, `skip`, frame cache), `lzss_uncompress`, `decode_mvdv` (vector tables + skip mask + block indices), output `AV_PIX_FMT_YUV444P`.
- **Dependencies:** bytestream/get_bits helpers, image buffer utilities, FFmpeg decode framework.
- **Integration role:** Decodes intra/inter block vectors into frame planes; maintains previous frame via `ff_reget_buffer`.
- **Risks/study notes:** Strong assumptions on block geometry (`width/height` multiples of 4); malformed index/mask/compressed streams can trigger invalid-data exits.

### `sources/multimedia/ffmpeg/libavcodec/mimic.c`
- **Purpose:** Mimic video decoder with Huffman-coded DCT blocks, motion/backreference behavior, and frame-history ring.
- **Important symbols/config:** `MimicContext` (16-frame `ProgressFrame` ring, DSP contexts, custom VLC table), `vlc_decode_block`, `decode`, `flip_swap_frame`, thread update hook.
- **Dependencies:** multiple DSP modules (`idct`, `hpel`, `blockdsp`, `bswapdsp`), threading/progressframe APIs.
- **Integration role:** Frame-thread-capable decoder (`AV_CODEC_CAP_FRAME_THREADS`) with explicit progress synchronization for inter-block dependencies.
- **Risks/study notes:** Complex threading/state (current/previous indices + backrefs); limited supported resolutions; fragile on bad backreference indices.

### `sources/multimedia/ffmpeg/libavcodec/misc4.c`
- **Purpose:** Micronas SC-4 audio decoder (nibble-based predictive ADPCM-like reconstruction).
- **Important symbols/config:** `steps[]`, `diffs[]`, per-channel predictor state (`weights_tab`, `diffs_tab`, `last_step`, `pred`), `decode()` + adaptive prediction math.
- **Dependencies:** bytestream, math/clipping helpers, FFmpeg audio decode API.
- **Integration role:** Produces `AV_SAMPLE_FMT_S16`; frame size fixed around 29 coded bytes (+ marker/terminator logic).
- **Risks/study notes:** Correct sample-rate marker handling is important; predictor math uses fixed-point saturation paths that are easy to destabilize if modified.

### `sources/multimedia/ffmpeg/libavcodec/misc4_parser.c`
- **Purpose:** Parser for SC-4 framing, splitting stream by sample-rate-derived marker.
- **Important symbols/config:** `ParseContext` state machine, `misc4_parse`, marker selection based on `sample_rate`, `ff_combine_frame`.
- **Dependencies:** FFmpeg parser core.
- **Integration role:** Ensures decoder receives packetized SC-4 frames when input is not pre-framed.
- **Risks/study notes:** If `sample_rate` is unset/unsupported, marker stays `0` and sync quality can degrade; relies on rolling 32-bit state pattern matching.

### `sources/multimedia/ffmpeg/libavcodec/mjpeg.h`
- **Purpose:** Shared MJPEG/JPEG constants and predictor macro used by encoder/decoder codepaths.
- **Important symbols/config:** `enum JpegMarker` (SOF/DHT/DQT/SOS/APPn/RSTn/etc.), `PREDICT(...)` macro for lossless predictor modes.
- **Dependencies:** Header-only, consumed by MJPEG implementation files.
- **Integration role:** Centralizes marker IDs and predictor semantics for consistent parsing/encoding behavior.
- **Risks/study notes:** Macro-based predictor logic is compact but easy to misuse; marker enum completeness matters for robust JPEG variant handling.

