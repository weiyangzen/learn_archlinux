# Research: sources/multimedia/ffmpeg/libavcodec/d3d12va_encode_hevc.c

Source group: `group-023320-567238d46364`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/d3d12va_encode.c`
- **Purpose:** Core D3D12 video encode backend shared by H.264/HEVC/AV1 wrappers; manages device capability checks, command submission, sync, buffer lifecycle, GOP/RC/intra-refresh setup, and packet output.
- **Important symbols/config:** `D3D12VAEncodeContext`, `D3D12VAEncodePicture`, `ff_d3d12va_encode_init/close/receive_packet`, `d3d12va_encode_issue/output/wait`, RC mode table (`CQP/CBR/VBR/QVBR`), ROI path via `AV_FRAME_DATA_REGIONS_OF_INTEREST`, allocator reuse queue (`AVFifo`), `CONFIG_AV1_D3D12VA_ENCODER`, `CONFIG_D3D12_INTRA_REFRESH`.
- **Dependencies:** FFmpeg hw-base encode framework (`ff_hw_base_*`), AVHWFrames D3D12 context types, D3D12/D3D12Video interfaces (`ID3D12VideoDevice3`, `ID3D12VideoEncodeCommandList2`), codec-specific hooks from `D3D12VAEncodeType`.
- **Integration role:** Acts as the common execution engine; codec files only provide profile/caps/bitstream header/picture-control specifics through callbacks.
- **Risks:** `d3d12va_encode_get_buffer_size()` maps `resolved_metadata` but returns on some error paths without unmapping; command/resource state transitions are complex and fragile; ROI map typing (`INT8` vs `INT16`) depends on correct codec branching; many allocations in hot path increase failure surface.
- **Study notes:** Trace lifecycle: `ff_d3d12va_encode_init` → per-frame `init/issue/output/free` via `FFHWEncodePictureOperation`; understand texture-array mode and fence sequencing first before codec-specific files.

### `sources/multimedia/ffmpeg/libavcodec/d3d12va_encode.h`
- **Purpose:** Shared API/types/macros for D3D12 encoders.
- **Important symbols/config:** `D3D12VAEncodeContext`, `D3D12VAEncodeType` callback vtable, `D3D12VAEncodeProfile`, RC mode enum/table type, option macro blocks (`D3D12VA_ENCODE_COMMON_OPTIONS`, `D3D12VA_ENCODE_RC_OPTIONS`), motion-estimation precision feature gating macro.
- **Dependencies:** FFmpeg codec core, hwconfig/hw-base-encode headers, D3D12 types from hwcontext headers.
- **Integration role:** Contract between common engine (`d3d12va_encode.c`) and per-codec implementations.
- **Risks:** Heavy macro-driven options can hide behavior differences across codecs; correctness depends on each codec fully populating required callbacks and freeing allocated sub-structures.
- **Study notes:** Read this first to decode field ownership and callback responsibilities.

### `sources/multimedia/ffmpeg/libavcodec/d3d12va_encode_av1.c`
- **Purpose:** AV1-specific D3D12 encode implementation: capability probing, sequence/picture control, AV1 OBU construction, post-encode metadata-driven frame-header patching, and packet assembly.
- **Important symbols/config:** `D3D12VAEncodeAV1Context`, AV1 profile table, `d3d12va_encode_type_av1`, `d3d12va_encode_av1_get_encoder_caps/init_sequence_params/init_picture_params/get_coded_data`, `picture_header_list` FIFO, `post_encode_values_flag`.
- **Dependencies:** AV1 CBS (`cbs_av1`), AV1 level helpers, common D3D12 encode backend/hooks, D3D12 AV1 codec config/support structs.
- **Integration role:** Supplies AV1 codec hooks consumed by the shared engine; registers `ff_av1_d3d12va_encoder`.
- **Risks:** `d3d12va_encode_av1_write_picture_header()` ignores `av_fifo_read` return value; stale/empty header queue could corrupt output. B-frame path explicitly unimplemented (`AVERROR_PATCHWELCOME`) despite shared flags indicating B-picture capabilities.
- **Study notes:** Key AV1 path is “HW bitstream tile data + software-authored OBU headers”; metadata resolve step is essential for final compliant frame headers.

### `sources/multimedia/ffmpeg/libavcodec/d3d12va_encode_h264.c`
- **Purpose:** H.264-specific D3D12 encode hooks for SPS/PPS emission, capability negotiation, GOP/RC tuning, and per-picture reference/control data.
- **Important symbols/config:** `D3D12VAEncodeH264Context`, `d3d12va_encode_type_h264`, level/profile maps, `d3d12va_encode_h264_init_sequence_params/get_encoder_caps/init_picture_params`, options (`qp`, `profile`, `level`, `deblock`, `coder`).
- **Dependencies:** H.264 CBS and hw_base_encode_h264 helpers, D3D12 video encode support/config structs, shared backend.
- **Integration role:** Codec plugin behind `ff_h264_d3d12va_encoder`, using generic command submission/output from common encode file.
- **Risks:** Reference descriptor indices are software-built and must stay consistent with command submission reference ordering; CABAC fallback behavior changes user intent silently (warning only).
- **Study notes:** Compare this with HEVC implementation to understand common pattern vs codec-specific picture-control structure fields.

### `sources/multimedia/ffmpeg/libavcodec/d3d12va_encode_hevc.c`
- **Purpose:** HEVC-specific D3D12 encode hooks: codec configuration selection, VPS/SPS/PPS generation, level/tier mapping, reference picture descriptors, and RC/GOP setup.
- **Important symbols/config:** `D3D12VAEncodeHEVCContext`, `hevc_config_support_sets`, `d3d12va_encode_type_hevc`, `d3d12va_encode_hevc_get_encoder_caps/init_sequence_params/init_picture_params`.
- **Dependencies:** HEVC CBS + hw_base_encode_h265 helpers, D3D12 HEVC config/support/level structs, shared encode backend.
- **Integration role:** Registers `ff_hevc_d3d12va_encoder`; delegates generic async encode pipeline to common core.
- **Risks:** Potential precedence bug in GOP power-of-two check: `if (base_ctx->gop_size & base_ctx->gop_size - 1 == 0)` likely evaluates incorrectly without parentheses; may produce wrong `log2_max_pic_order_cnt_lsb_minus4`.
- **Study notes:** HEVC path has the richest codec-config negotiation (CU/TU sizes, SAO/AMP/transform skip flags); useful reference for device capability-driven parameterization.

### `sources/multimedia/ffmpeg/libavcodec/d3d12va_h264.c`
- **Purpose:** D3D12 hardware decode accelerator for H.264 using DXVA-style parameter structs and slice control.
- **Important symbols/config:** `H264DecodePictureContext`, `d3d12va_h264_start_frame/decode_slice/end_frame`, `update_input_arguments`, `ff_h264_d3d12va_hwaccel`.
- **Dependencies:** H.264 decoder internals (`H264Context`), DXVA fill helpers (`ff_dxva2_h264_fill_*`), common D3D12 decode submit function (`ff_d3d12va_common_end_frame`).
- **Integration role:** Bridge from software parser to D3D12 decode API; constructs per-frame control buffers and bitstream payload.
- **Risks:** Fixed `MAX_SLICES` hard limit; uses raw pointer arithmetic against first-slice buffer base, so malformed slice ordering/fragmentation assumptions could break.
- **Study notes:** Pattern (start/reset → collect slices → map/copy bitstream → submit) is reused across other D3D12 decode codecs.

### `sources/multimedia/ffmpeg/libavcodec/d3d12va_hevc.c`
- **Purpose:** D3D12 hardware decode accelerator for HEVC.
- **Important symbols/config:** `HEVCDecodePictureContext`, `d3d12va_hevc_*` frame functions, profile selection in `d3d12va_hevc_decode_init`, `ff_hevc_d3d12va_hwaccel`.
- **Dependencies:** HEVC decoder internals, DXVA HEVC parameter/scaling-list fillers, common D3D12 decode submit path.
- **Integration role:** HEVC-specific slice packing and profile negotiation feeding shared decode backend.
- **Risks:** Same fixed-slice-count and contiguous-bitstream assumptions as H.264 path; profile mismatch path for `MAIN_STILL_PICTURE` depends on `AV_HWACCEL_FLAG_ALLOW_PROFILE_MISMATCH`.
- **Study notes:** Good comparison point for how decode profile fallback/error handling differs per codec.

### `sources/multimedia/ffmpeg/libavcodec/d3d12va_mpeg2.c`
- **Purpose:** D3D12 hardware decode path for MPEG-2.
- **Important symbols/config:** `D3D12DecodePictureContext`, `d3d12va_mpeg2_*`, `INVALID_REF` handling (`wDeblockedPictureIndex`), `ff_mpeg2_d3d12va_hwaccel`.
- **Dependencies:** MPEG decoder state, DXVA2 MPEG-2 fill helpers, D3D12 decode common submit.
- **Integration role:** Legacy codec acceleration using same generic D3D12 decode command interface.
- **Risks:** Large static `MAX_SLICES` arrays per picture context; relies on mb-count derivation for final slice macroblock counts.
- **Study notes:** Simpler than H.264/HEVC due to direct bitstream copy without start-code re-injection logic.

### `sources/multimedia/ffmpeg/libavcodec/d3d12va_vc1.c`
- **Purpose:** D3D12 hardware decode for VC-1/WMV3 with VC-1 start-code handling.
- **Important symbols/config:** `D3D12DecodePictureContext`, `d3d12va_vc1_*`, conditional marker stripping/insertion, dual-profile init attempt (`VC1_D2010` then fallback `VC1`), `ff_wmv3_d3d12va_hwaccel`/`ff_vc1_d3d12va_hwaccel`.
- **Dependencies:** VC-1 + MPEG decode contexts, DXVA VC-1 helpers, common D3D12 decode submit function.
- **Integration role:** Codec-specific bitstream normalization and slice metadata for shared decode execution.
- **Risks:** Start-code rewriting for field pictures is stateful (`second_field`) and easy to regress; fixed slice cap.
- **Study notes:** Useful for understanding codec-specific pre-submit bitstream transformation in this subsystem.

### `sources/multimedia/ffmpeg/libavcodec/d3d12va_vp9.c`
- **Purpose:** D3D12 hardware decode for VP9, single-slice control style.
- **Important symbols/config:** `VP9DecodePictureContext`, `d3d12va_vp9_*`, profile-based decode profile selection (`VP9` vs `VP9_10BIT_PROFILE2`), `ff_vp9_d3d12va_hwaccel`.
- **Dependencies:** VP9 shared decoder context, DXVA VP9 fill helper, common D3D12 decode submission.
- **Integration role:** Lightweight VP9 adapter to common D3D12 decode path.
- **Risks:** Assumes one effective slice descriptor (`DXVA_Slice_VPx_Short`) updated per chunk; fragmented input behavior depends on caller sequencing.
- **Study notes:** Minimal example of D3D12 hwaccel glue in FFmpeg.

### `sources/multimedia/ffmpeg/libavcodec/dca.c`
- **Purpose:** DTS/DCA shared parsing and bitstream-normalization utilities used by decoders/parsers.
- **Important symbols/config:** tables `ff_dca_sampling_freqs`, `ff_dca_freq_ranges`, `ff_dca_bits_per_sample`; `avpriv_dca_convert_bitstream`; `ff_dca_parse_core_frame_header`; wrapper `avpriv_dca_parse_core_frame_header`.
- **Dependencies:** syncword constants, bitreader/bitwriter helpers, DCA core header definitions.
- **Integration role:** Normalizes endian/14-bit stream formats and validates core frame headers before decode.
- **Risks:** Conversion truncates to `max_size`; callers must ensure buffer sizing and handle partial output safely.
- **Study notes:** Header parse returns codec-specific negative parse errors internally, translated to `AVERROR_INVALIDDATA` by public wrapper.

### `sources/multimedia/ffmpeg/libavcodec/dca.h`
- **Purpose:** DTS/DCA public/internal declarations for frame header parsing, speaker/layout enums, extension masks, and lookup tables.
- **Important symbols/config:** `DCACoreFrameHeader`, `DCAParseError`, speaker and layout masks, `ff_dca_count_chs_for_mask()`, function declarations for conversion/header parsing.
- **Dependencies:** `get_bits.h`, libavutil bit/byte helpers.
- **Integration role:** Shared contract for DCA parser/decoder modules.
- **Risks:** Large enum/mask surface can cause subtle mapping bugs if downstream code assumes channel-order semantics incorrectly.
- **Study notes:** Pair with `dca.c` for actual validation rules and with `dca_core.h`/decoder files for usage.

