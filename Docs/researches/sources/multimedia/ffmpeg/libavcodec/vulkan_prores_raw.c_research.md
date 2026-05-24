# Research: sources/multimedia/ffmpeg/libavcodec/vulkan_prores_raw.c

Source group: `group-023402-96b03dccf245`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/vulkan_ffv1.c`
- **Purpose:** Vulkan compute hwaccel path for FFV1 decode (not Vulkan Video decode queues), using custom SPIR-V kernels for setup/reset/decode.
- **Important symbols/config:** `ff_vk_dec_ffv1_desc`; per-frame state in `FFv1VulkanDecodePicture`; shared state in `FFv1VulkanDecodeContext`; shader init (`init_setup_shader/init_reset_shader/init_decode_shader`); `RGB_LINECACHE`; AC mode switching (`AC_GOLOMB_RICE` vs range coder); feature gates on `f->version/micro_version`.
- **Dependencies:** `vulkan_decode.h` framework, `ffv1.h`, `ffv1_vulkan.h`, Vulkan sync/buffer helpers (`ff_vk_exec_*`, `ff_vk_shader_*`, `ff_vk_buf_barrier`, `ff_vk_frame_barrier`), embedded SPIR-V blobs.
- **Integration role:** Registers `ff_ffv1_vulkan_hwaccel` and wires FFV1 callbacks (`start_frame/decode_slice/end_frame/free_frame_priv/init`) into the generic Vulkan decode runtime.
- **Risks:** Very synchronization-heavy; mismatch in barriers/layout transitions can corrupt output. State reuse across P-frames (`slice_state` ref from previous picture) is fragile. Error paths in `vk_ffv1_end_frame` use `fail: return 0`, which can mask failures.
- **Study notes:** Trace data flow as: slice ingestion -> setup shader (metadata/init) -> reset shader (probabilities) -> decode shader (pixels). Pay attention to RGB path with temporary `dpb_frame` and float-map buffer for newer bitstreams.

### `sources/multimedia/ffmpeg/libavcodec/vulkan_h264.c`
- **Purpose:** H.264 Vulkan Video decode backend; maps FFmpeg H.264 parser/DPB state into Vulkan `StdVideo` and decode session structures.
- **Important symbols/config:** `ff_vk_dec_h264_desc`; `H264VulkanDecodePicture`; `vk_h264_fill_pict`; SPS/PPS translators (`set_sps`, `set_pps`); session param creation (`vk_h264_create_params`); maintenance2 inline parameters path.
- **Dependencies:** `h264dec.h`, `h264_ps.h`, Vulkan video decode structs (`VkVideoDecodeH264*`, `StdVideo*`), shared decode engine (`ff_vk_decode_*`).
- **Integration role:** Exposes `ff_h264_vulkan_hwaccel`; frame lifecycle builds reference slots, slice offsets, picture info, then calls `ff_vk_decode_frame`.
- **Risks:** Correct DPB slot mapping is critical; duplicate/missed refs can break decode. Level/profile mapping defaults can hide unsupported values. Session params are lazily created and must stay consistent with active SPS/PPS.
- **Study notes:** Compare FFmpeg SPS/PPS fields to Vulkan `StdVideo` fields carefully; this file is mostly structure translation plus reference-slot bookkeeping.

### `sources/multimedia/ffmpeg/libavcodec/vulkan_hevc.c`
- **Purpose:** HEVC Vulkan Video decode backend with extensive VPS/SPS/PPS-to-StdVideo conversion and dynamic session-parameter building.
- **Important symbols/config:** `ff_vk_dec_hevc_desc`; `HEVCHeaderSet` family for staging std headers; `alloc_hevc_header_structs`; `set_vps/set_sps/set_pps`; `vk_hevc_start_frame` ref set assembly; maintenance2 inline parameter path.
- **Dependencies:** HEVC decoder internals (`hevcdec.h`, `ps.h`, scan/data tables), Vulkan H.265 decode structs, generic Vulkan decode framework.
- **Integration role:** Registers `ff_hevc_vulkan_hwaccel`; translates active parameter sets, prepares DPB references, appends slice offsets, submits through `ff_vk_decode_frame`.
- **Risks:** Complex memory layout for header staging (`dec->hevc_headers`) can be error-prone if sizes/indexing drift. Spec ambiguity is acknowledged for STRPS ordering (“probably incorrect” note), so interop edge cases are possible.
- **Study notes:** Start from `vk_hevc_end_frame` and work backward into parameter creation; keep a map of HEVC syntax elements to `StdVideoH265*` fields.

### `sources/multimedia/ffmpeg/libavcodec/vulkan_prores.c`
- **Purpose:** ProRes decode on Vulkan compute via two shaders: entropy/VLD pass and IDCT pass.
- **Important symbols/config:** `ff_vk_dec_prores_desc`; `ProresVulkanDecodePicture` metadata layout offsets (`slice_offsets`, `qmat`, `mb_params`); push constants in `ProresVkParameters`; shader init in `init_decode_shader/init_idct_shader`.
- **Dependencies:** `proresdec.h`, Vulkan decode helpers, SPIR-V blobs `ff_prores_vld_*` and `ff_prores_idct_*`.
- **Integration role:** `ff_prores_vulkan_hwaccel` performs frame prep, packs per-slice metadata, dispatches VLD then IDCT over storage images.
- **Risks:** Explicit alignment/offset packing into one metadata buffer must match shader expectations exactly. Interlaced/field handling (`first_field`) requires precise clear/barrier behavior. `init_*_shader` fail labels return `0`, which appears to risk silent init failure.
- **Study notes:** Validate descriptor bindings against shader code first; then inspect dispatch geometry math (`slice_count`, `mb_height`, `mb_width`).

### `sources/multimedia/ffmpeg/libavcodec/vulkan_prores_raw.c`
- **Purpose:** ProRes RAW Vulkan compute decoder, split into decode and IDCT shader passes with per-tile metadata.
- **Important symbols/config:** `ff_vk_dec_prores_raw_desc`; `TileData`; `DecodePushData` (`pkt_data`, `qmat`, `lin_curve`); per-frame tile table in `frame_data_buf`; version-based IDCT specialization (`nb_blocks`).
- **Dependencies:** `prores_raw.h`, Vulkan decode helpers, `ff_prores_raw_decode_*` / `ff_prores_raw_idct_*` SPIR-V binaries.
- **Integration role:** `ff_prores_raw_vulkan_hwaccel` maps packet/tile slices, clears destination image, dispatches decode then IDCT over tile grid (`nb_tw`, `nb_th`).
- **Risks:** Tile offset handling differs between host-mapped and copied-slice paths; mismatch can desync tile reads. Push-constant size differs by pass (`offsetof(DecodePushData, qmat)` vs full struct), so binding expectations must stay aligned.
- **Study notes:** Follow one tile through `decode_slice` -> `TileData` -> descriptor/push constants in `end_frame`.

### `sources/multimedia/ffmpeg/libavcodec/vulkan_video.c`
- **Purpose:** Shared Vulkan video utility layer: format/pixfmt mapping, profile/level conversions, view creation, and video session memory lifecycle.
- **Important symbols/config:** `vk_format_map`; converters (`ff_vk_pix_fmt_from_vkfmt`, depth/chroma/profile/level helpers); `ff_vk_create_view`; `ff_vk_video_common_init/uninit`.
- **Dependencies:** Vulkan video KHR APIs and FFmpeg Vulkan context/memory helpers (`ff_vk_alloc_mem`).
- **Integration role:** Foundational support used by codec-specific Vulkan video decoders/encoders to create sessions and map codec metadata.
- **Risks:** Mapping table incompleteness can produce `AV_PIX_FMT_NONE`/invalid depth; callers must handle this. Session memory allocation/bind failures require strict cleanup sequencing.
- **Study notes:** Treat this as the codec-agnostic substrate; understanding `ff_vk_video_common_init` is key to debugging all Vulkan Video session setup issues.

### `sources/multimedia/ffmpeg/libavcodec/vulkan_video.h`
- **Purpose:** Public/internal header for Vulkan video shared helpers and `FFVkVideoCommon` session state.
- **Important symbols/config:** Version macros (`CODEC_VER_*`), `FFVkVideoCommon` fields (session handle, bound memories, layered DPB resources), function prototypes for mappings, conversions, view/session management.
- **Dependencies:** `avcodec.h`, `libavutil/vulkan.h`, `vk_video_codecs_common.h`.
- **Integration role:** Contract used by codec backends (`vulkan_h264.c`, `vulkan_hevc.c`, `vulkan_vp9.c`, etc.) and shared decode infrastructure.
- **Risks:** Header/API drift from implementation can break compile/runtime assumptions across codecs.
- **Study notes:** Keep this file open while reading codec files; it defines the common vocabulary for Vulkan session and format negotiation.

### `sources/multimedia/ffmpeg/libavcodec/vulkan_vp9.c`
- **Purpose:** VP9 Vulkan Video decode backend; builds Vulkan picture info from VP9 headers and reference frames.
- **Important symbols/config:** `ff_vk_dec_vp9_desc`; `VP9VulkanDecodePicture`; frame-id allocation (`frame_id_set/frame_id`); remap of interpolation filter; construction of `StdVideoDecodeVP9PictureInfo`.
- **Dependencies:** `vp9dec.h`, `vulkan_decode.h`, VP9 CBS/decoder state structures, Vulkan VP9 decode structs.
- **Integration role:** Registers `ff_vp9_vulkan_hwaccel`; lifecycle: gather refs and per-frame syntax, push slice payload, submit via `ff_vk_decode_frame`.
- **Risks:** Manual `frame_id` slot tracking can collide or leak if lifecycle invariants break. Deduplication of refs by slot index is subtle and critical for valid decode references.
- **Study notes:** Focus on `vk_vp9_start_frame`; most correctness is in mapping VP9 header fields and reference slots into Vulkan structures.

### `sources/multimedia/ffmpeg/libavcodec/vvc.h`
- **Purpose:** Shared VVC (H.266) constants/enums used across parser/decoder code.
- **Important symbols/config:** `VVCNALUnitType`, `VVCSliceType`, `VVCAPSType`; many hard limits (`VVC_MAX_*`) derived from spec clauses (layers, SPS/PPS counts, DPB, tiles, slices, entry points, dimensions).
- **Dependencies:** None beyond standard headers; consumed by VVC parser/decoder modules.
- **Integration role:** Centralizes spec-bound limits and symbolic NAL/slice values to avoid magic numbers in parser/decoder code.
- **Risks:** Any stale or incorrect bound can cause invalid rejection or insufficient allocation under edge streams.
- **Study notes:** Comments tie constants to spec sections; useful as a quick compliance index when auditing VVC code paths.

### `sources/multimedia/ffmpeg/libavcodec/vvc_parser.c`
- **Purpose:** VVC parser that groups NAL units into access units (AUs), extracts key stream metadata, and sets parser/codec context fields.
- **Important symbols/config:** `VVCParserContext`; frame boundary logic (`find_frame_end`); AU detection (`AuDetector`, `is_au_start`, POC derivation in `get_slice_poc`); metadata extraction (`set_parser_ctx`); CBS integration.
- **Dependencies:** CBS (`cbs.h`, `cbs_h266.h`), parser core (`parser.h`, `parser_internal.h`), VVC enums/constants.
- **Integration role:** Implements `ff_vvc_parser` used before decode to provide framed AU packets and contextual fields (format, dimensions, keyframe, timing, color).
- **Risks:** AU boundary logic depends on nuanced NAL/header conditions; malformed streams can stress assumptions. POC calculation explicitly follows VTM behavior over strict spec, which is pragmatic but notable.
- **Study notes:** Read in order: boundary detection -> PU parse -> AU combine -> parser ctx updates. This file is key for demux/bitstream robustness.

### `sources/multimedia/ffmpeg/libavcodec/wavarc.c`
- **Purpose:** Decoder for WavArc audio codec with multiple block modes (`0CPY`, `1DIF`, `2SLP/3NLP/4ALP`, `5ELP`) and optional arithmetic-coded residuals.
- **Important symbols/config:** `WavArcContext` (predictors, filters, arithmetic coder state, rolling bitstream buffer); mode decoders (`decode_0cpy`, `decode_1dif`, `decode_2slp`, `decode_5elp`); entropy helpers (`get_urice/get_srice`, arithmetic model/normalize).
- **Dependencies:** FFmpeg bitreader/unary/math helpers, codec core decode API, WAV-like extradata parsing.
- **Integration role:** `ff_wavarc_decoder` validates extradata, accumulates packet data into internal bitstream, decodes one frame of planar `U8P` or `S16P`.
- **Risks:** Stateful bitstream buffering (`bitstream_index/size`, `skip`) can desync on malformed input; arithmetic coder path has many validity checks and frequent `INVALIDDATA` exits. Several fixed-size arrays require strict bounds discipline.
- **Study notes:** Start with `wavarc_init` codec-tag mode selection, then follow `wavarc_decode` dispatcher; `do_stereo` and predictor history handling explain inter-channel reconstruction.

