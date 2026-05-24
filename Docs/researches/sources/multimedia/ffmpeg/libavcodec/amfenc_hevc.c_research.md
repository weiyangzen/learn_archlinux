# Research: sources/multimedia/ffmpeg/libavcodec/amfenc_hevc.c

Source group: `group-023304-3f3296426ba1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/amfdec.c`
- **Purpose**: Implements AMD AMF hardware video decoders (H.264/HEVC/VP9/AV1) for FFmpeg, including init, packet submission, output retrieval, draining, resolution-change handling, and AMF-surface to `AVFrame` conversion.
- **Important symbols/config**:
  - `amf_hw_configs`: advertises `AV_PIX_FMT_AMF_SURFACE` with AMF device/frames contexts.
  - `amf_init_decoder()`: selects AMF decoder component, sets color/timestamp/latency/DPB/SAV options, extradata, pool sizing.
  - `amf_decode_init()/amf_decode_frame()/amf_receive_frame()`: lifecycle and decode loop.
  - `amf_init_frames_context()`: reconfigures hw frame pool (incl. resolution changes).
  - AVOptions: `decoder_mode`, `timestamp_mode`, `surface_pool_size`, `dpb_size`, `lowlatency`, `smart_access_video`, `skip_transfer_sav`, `copy_output`.
- **Dependencies**: AMF runtime interfaces (`AMFComponent`, `AMFSurface`, properties), FFmpeg hwcontext AMF helpers (`av_amf_*`), decode core (`ff_decode_get_packet`, `ff_decode_frame_props`), optional D3D11/DXVA2 interop headers.
- **Integration role**: Backend for `*_amf` decoders; bridges FFmpeg packet/frame API with AMF component API and exposes hardware frames to downstream filters/encoders.
- **Risks/edge cases**:
  - Driver-version branching (`amf_legacy_driver_no_bitness_detect`) changes codec/format behavior.
  - Busy-wait loops on `AMF_DECODER_NO_FREE_SURFACES` (`av_usleep`) can add latency/CPU overhead.
  - Resolution-change path drains/reinits; fragile if properties unavailable.
  - Surface pool clamped to 100; may constrain high-thread/high-latency pipelines.
- **Study notes**: Trace ownership carefully (`Acquire/Release`, `av_buffer_create` callbacks) and follow drain state flags (`drain`, `resolution_changed`, `dimensions_initialized`) for correctness.

## `sources/multimedia/ffmpeg/libavcodec/amfdec.h`
- **Purpose**: Declares `AMFDecoderContext` used by AMF decoder implementation.
- **Important symbols/config**:
  - Holds AMF device/component pointers (`device_ctx_ref`, `decoder`), output format, runtime flags, and exposed decoder options.
  - State fields: `drain`, `resolution_changed`, `dimensions_initialized`, cached `in_pkt`.
- **Dependencies**: AMF SDK decoder/core headers; FFmpeg core structs (`AVClass`, `AVPacket`, hwcontext AMF).
- **Integration role**: Shared private state contract between decoder registration/AVOptions and `amfdec.c` logic.
- **Risks**: Option/state coupling is implicit; adding fields without synchronized option/init/close handling can leak state or break behavior.
- **Study notes**: Treat this as the ABI of internal AMF decode state; compare against `OFFSET(...)` option tables in `amfdec.c`.

## `sources/multimedia/ffmpeg/libavcodec/amfenc.c`
- **Purpose**: Common AMF encoder backend used by H.264/HEVC/AV1 wrappers; handles device setup, frame submission, output polling, timestamp/DTS handling, and packet extraction.
- **Important symbols/config**:
  - `ff_amf_pix_fmts`: allowed input formats (system + hw surfaces).
  - `ff_amf_encode_init()/ff_amf_encode_close()`: generic lifecycle.
  - `amf_submit_frame()`, `amf_query_output()`, `ff_amf_receive_packet()`: async encode pipeline.
  - Per-frame metadata plumbing via dynamic property names: `PTS_PROP`, `AMF_AV_FRAME_REF`.
- **Dependencies**: AMF API, FFmpeg encode helpers (`ff_encode_get_frame`, `ff_get_encode_buffer`, stats side-data), hwcontext derivation, optional D3D11/DXVA2 wrapping.
- **Integration role**: Core implementation reused by codec-specific init files; provides uniform async behavior and memory ownership rules.
- **Risks/edge cases**:
  - Pointer serialization into `int64` (`amf_store_attached_frame_ref`) assumes pointer-size compatibility.
  - Async queue backpressure (`AMF_INPUT_FULL`) plus manual sleep/poll can stall under load.
  - DTS delay computation depends on timestamp FIFO consistency.
  - HDR metadata attach path and surface resubmission logic are failure-prone if property calls fail.
- **Study notes**: Understand queue invariants (`submitted_frame`, `encoded_frame`, `hwsurfaces_in_queue`, `output_list`) before changing latency or drain behavior.

## `sources/multimedia/ffmpeg/libavcodec/amfenc.h`
- **Purpose**: Declares shared AMF encoder context, exported common functions, supported formats, and error macro.
- **Important symbols/config**:
  - `AMFEncoderContext`: very large option/state structure (static + dynamic + per-codec + preanalysis controls).
  - `MAX_LOOKAHEAD_DEPTH` and queue-related fields (`hwsurfaces_in_queue_max`, `query_timeout_supported`, FIFOs).
  - API: `ff_amf_encode_init`, `ff_amf_encode_close`, `ff_amf_receive_packet`, `ff_amfenc_hw_configs`, `ff_amf_pix_fmts`.
- **Dependencies**: AMF encoder component headers (VCE/HEVC/AV1), FFmpeg hwconfig/FIFO infrastructure.
- **Integration role**: Common contract between codec-specific AMF encoders and shared backend.
- **Risks**: Many fields are tri-state (`-1/0/1`) and interpreted differently per codec; easy to misconfigure or regress behavior.
- **Study notes**: Map each option field to where it is consumed (`amfenc_*.c`) to avoid dead or conflicting controls.

## `sources/multimedia/ffmpeg/libavcodec/amfenc_av1.c`
- **Purpose**: AV1-specific AMF encoder wrapper: AVOptions surface, AMF property mapping, AV1-specific capability logic, and codec registration.
- **Important symbols/config**:
  - Huge `options[]` table covers usage, level/profile, RC, AQ, alignment, preanalysis, B-frame behavior, SAV, latency.
  - `amf_encode_init_av1()`: sets static/dynamic AMF properties, determines RC mode, checks alignment, applies preanalysis, enables query-timeout, initializes encoder, fetches extradata, emits cropping side-data.
  - `ff_av1_amf_encoder`: codec registration entry.
- **Dependencies**: common backend (`ff_amf_encode_init/receive_packet/close`), AMF AV1 property constants/caps, FFmpeg side-data APIs.
- **Integration role**: Translates FFmpeg AVCodecContext + AVOptions into AMF AV1 settings then delegates runtime packet flow to common AMF encode core.
- **Risks/edge cases**:
  - RC mode can be auto-overridden later (`if (avctx->bit_rate > 0) ... CBR`), potentially surprising.
  - Alignment/crop handling has driver fallback assumptions (defaults 64x16).
  - Reused option unit labels (`none`, `high`, etc.) in one table require careful parsing behavior.
  - Capability-dependent B-frame setup may silently downgrade.
- **Study notes**: Validate behavior across GPU generations/drivers, especially alignment modes, adaptive mini-GOP, and query-timeout support.

## `sources/multimedia/ffmpeg/libavcodec/amfenc_h264.c`
- **Purpose**: H.264-specific AMF encoder wrapper with extensive AVOptions and AMF property configuration.
- **Important symbols/config**:
  - `options[]`: usage/profile/level/RC/QP/VBAQ/B-frames/coder/ME/AUD/SAV/preanalysis.
  - `amf_encode_init_h264()`: maps FFmpeg settings to AMF H.264 properties, selects RC mode, handles B-frame capability, initializes encoder, extracts extradata.
  - `ff_h264_amf_encoder`: codec registration, defaults include loop filter and slices.
- **Dependencies**: AMF H.264 + PreAnalysis components, common AMF encode backend.
- **Integration role**: Codec-specific policy/config layer over shared async AMF encoding engine.
- **Risks/edge cases**:
  - Explicit rejection of 10-bit input for H.264.
  - CQP mode force-disables preencode/VBAQ; user options may be ignored with warnings.
  - Capability probing for B-frames can fail; fallback is warning + no B-frames.
  - Many dynamic property sets assume AMF property availability; driver variance risk.
- **Study notes**: For tuning issues, inspect the RC autodetect branch first, then B-frame capability path and post-init dynamic controls.

## `sources/multimedia/ffmpeg/libavcodec/amfenc_hevc.c`
- **Purpose**: HEVC-specific AMF encoder wrapper with bit-depth/profile logic, RC setup, preanalysis controls, and codec registration.
- **Important symbols/config**:
  - `options[]`: HEVC usage/profile/tier/level/bitdepth/RC/header insertion/latency/preanalysis/etc.
  - `amf_encode_init_hevc()`: configures encoder, aligns profile with target bit depth, applies color/VUI controls, RC/autodetect, query-timeout, init, extradata fetch.
  - `ff_hevc_amf_encoder`: codec entry.
- **Dependencies**: AMF HEVC + PreAnalysis, common backend.
- **Integration role**: HEVC policy layer and property bridge into AMF, with runtime handled by shared code.
- **Risks/edge cases**:
  - Profile may be auto-corrected to match bit depth, mutating user intent (with warning).
  - Driver-dependent support for advanced controls (SAV/preanalysis/query-timeout).
  - Similar option-table name reuse (`none`, `high`, etc.) may confuse CLI users if not fully qualified.
- **Study notes**: Key difference vs H.264/AV1 is profile-bitdepth reconciliation; verify expected `avctx->profile` after init.

## `sources/multimedia/ffmpeg/libavcodec/amr.h`
- **Purpose**: Shared AMR utility header with inline bit-reordering helper for AMR frame parsing/decoding.
- **Important symbols/config**:
  - `R_TABLE_TYPE` controlled by `AMR_USE_16BIT_TABLES`.
  - `ff_amr_bit_reorder(...)`: interprets reorder table (field size/index/bit positions) and reconstructs per-field values.
- **Dependencies**: Minimal (`string.h`, `avcodec.h`); used by AMR codec implementations providing reorder tables.
- **Integration role**: Low-level bit unpack primitive reused across AMR codecs.
- **Risks**:
  - No bounds checking on `ord_table`/`data`; correctness depends on trusted tables and caller-provided buffer sizes.
  - Bit extraction assumes AMR bit ordering exactly matches table format.
- **Study notes**: To debug decode artifacts, verify reorder table definitions first; function logic is straightforward and table-driven.

## `sources/multimedia/ffmpeg/libavcodec/amr_parser.c`
- **Purpose**: Parser for AMR-NB/AMR-WB that splits incoming byte stream into complete AMR frame blocks and estimates bitrate.
- **Important symbols/config**:
  - Packed-size lookup tables: `amrnb_packed_size`, `amrwb_packed_size`.
  - `AMRParseContext`: tracks partial-frame state across calls (`remaining`, `current_channel`, cumulative stats).
  - `amr_parse()`: channel-aware frame size parsing, `ff_combine_frame()` assembly, duration assignment (160 NB / 320 WB samples).
- **Dependencies**: FFmpeg parser framework (`parser.h`, `parser_internal.h`), channel layout utilities.
- **Integration role**: Front-end parser feeding decoder with frame-aligned AMR packets and basic bitrate metadata.
- **Risks/edge cases**:
  - Assumes valid mode nibble for size table indexing.
  - Multichannel handling is stateful; malformed/truncated streams can desync `remaining/current_channel`.
  - Bitrate estimate is running average and may be unstable on short clips.
- **Study notes**: Inspect `remaining` transitions and `END_NOT_FOUND` path when diagnosing parser stalls or packet boundary issues.

