# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec_references_mgr.cpp

Source group: `group-021018-8330f1995a0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec.cpp`
- **Purpose**: Core Gallium `pipe_video_codec` decode implementation for D3D12; owns decoder lifecycle, per-frame decode flow (`begin_frame`/`decode_bitstream`/`end_frame`), queue submission, fences, and DPB reconfiguration handoff.
- **Important symbols/config**:
  - `d3d12_video_create_decoder`, `d3d12_video_decoder_destroy`
  - Frame pipeline: `d3d12_video_decoder_begin_frame`, `d3d12_video_decoder_decode_bitstream`, `d3d12_video_decoder_end_frame`, `d3d12_video_decoder_flush`
  - Capability/setup: `d3d12_video_decoder_check_caps_and_create_decoder`, `d3d12_video_decoder_create_command_objects`
  - Reconfig/reference path: `d3d12_video_decoder_prepare_for_decode_frame`, `d3d12_video_decoder_reconfigure_dpb`, `d3d12_video_decoder_refresh_dpb_active_references`
  - Async sloting: `d3d12_video_decoder_pool_current_index()` with modulo `D3D12_VIDEO_DEC_ASYNC_DEPTH`
- **Dependencies**: D3D12 video interfaces (`ID3D12VideoDevice`, decoder, heap, decode queue/list), Gallium `pipe_context`/`pipe_video_buffer`, codec-specific modules (`*_h264/hevc/av1/vp9`), DPB references manager, Mesa fence/resource helpers.
- **Integration role**: Acts as the codec-agnostic orchestrator; codec files only provide picture/slice/control conversion and ref semantics, while this file performs command recording, state transitions, upload sync, submission, and output fencing/copying.
- **Risks**:
  - Recursive split path for `num_buffers > 2` assumes start-code grouping via `size<=4`; malformed buffer arrays could mis-split.
  - Several fatal paths rely on `assert(false)` (debug-time fail-fast) rather than robust runtime recovery.
  - Fence cleanup in `sync_completion` references current-pool upload fence; correctness depends on fence/pool index discipline.
- **Study notes**: Trace one frame as: accumulate bitstream in CPU vector → build DXVA pic/slice buffers → upload bitstream via `buffer_subdata` + fence → record `DecodeFrame1` + barriers → flush decode queue → optional graphics copy if decode target is separate allocation.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec.h`
- **Purpose**: Public/internal decoder interface and primary state container (`struct d3d12_video_decoder`).
- **Important symbols/config**:
  - `D3D12_VIDEO_DEC_ASYNC_DEPTH = 36`
  - `InFlightDecodeResources` holds per-slot command allocator, fences, staged bitstream, GPU bitstream resource, pic/slice/qmatrix buffers, and keepalive refs for reconfig.
  - Function declarations for lifecycle, decode flow, reconfig, DPB sync, codec profile mapping.
- **Dependencies**: `d3d12_video_types.h`, `d3d12_video_dec_references_mgr.h`, Gallium pipe types, D3D12 COM types.
- **Integration role**: Contract layer shared by codec-specific files and core decode implementation; centralizes decoder state model.
- **Risks**:
  - Large mutable struct with many cross-function invariants (fence value, pool index, resource lifetime) is easy to misuse.
  - Template accessor `d3d12_video_decoder_get_current_dxva_picparams<T>` assumes `m_picParamsBuffer` currently holds `T`.
- **Study notes**: Start from this header to understand ownership boundaries and how per-frame state is partitioned by in-flight slot.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec_av1.cpp`
- **Purpose**: AV1-specific conversion and DPB semantics: pipe AV1 descriptors → DXVA AV1 pic/slice structures, reference remapping, frame info extraction.
- **Important symbols/config**:
  - `d3d12_video_decoder_dxva_picparams_from_pipe_picparams_av1`
  - `d3d12_video_decoder_prepare_dxva_slices_control_av1` (tile-based slice control)
  - `d3d12_video_decoder_refresh_dpb_active_references_av1`
  - `d3d12_video_decoder_prepare_current_frame_references_av1`
- **Dependencies**: `DXVA_PicParams_AV1`, `DXVA_Tile_AV1`, Gallium `pipe_av1_picture_desc`, DPB manager APIs.
- **Integration role**: Supplies AV1 branch logic invoked by codec-agnostic core at picparam/slice prep and DPB update points.
- **Risks**:
  - Uniform tile-spacing fix computes last row height using `frame_width` (likely should use height), potential tile geometry bug.
  - Reference index guard uses `<= _countof(pipe_av1->ref)` before indexing; boundary condition looks suspect.
  - Very verbose debug dump is useful but high noise/perf cost if enabled broadly.
- **Study notes**: AV1 path is tile-centric and carries many feature flags; verify mapping correctness against VAAPI field semantics when debugging decode artifacts.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec_av1.h`
- **Purpose**: AV1 DXVA structure definitions and AV1 helper API declarations.
- **Important symbols/config**:
  - `DXVA_AV1_INVALID_PICTURE_INDEX = 0xFF`
  - AV1 restoration enum constants
  - Packed structs: `DXVA_PicEntry_AV1`, `DXVA_PicParams_AV1`, `DXVA_Tile_AV1`, `DXVA_Status_AV1`
- **Dependencies**: `d3d12_video_types.h`; consumed by AV1 conversion/prepare code.
- **Integration role**: ABI/packing-critical translation layer between Gallium-side fields and D3D12 DXVA payload buffers.
- **Risks**:
  - Bitfield/packing sensitivity (`#pragma pack(1)`) makes layout correctness compiler/ABI-critical.
- **Study notes**: Treat as spec mirror; changes here must be validated against DXVA AV1 binary layout requirements.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec_h264.cpp`
- **Purpose**: H.264-specific DXVA picture/slice/qmatrix handling and DPB update policy.
- **Important symbols/config**:
  - `d3d12_video_decoder_dxva_picparams_from_pipe_picparams_h264`
  - `d3d12_video_decoder_prepare_dxva_slices_control_h264`
  - `d3d12_video_decoder_dxva_qmatrix_from_pipe_picparams_h264` (raster→zigzag via `vl_zscan_*`)
  - `d3d12_video_decoder_refresh_dpb_active_references_h264`
- **Dependencies**: `pipe_h264_picture_desc`, VA semantics, DXVA H264 structs/constants, DPB manager.
- **Integration role**: Handles H.264-specific quirks (field/reference flags, RefFrameList mapping, UsedForReferenceFlags construction, slice chopping semantics).
- **Risks**:
  - `height_in_mb` uses `std::ceil(decodeHeight / D3D12_VIDEO_H264_MB_IN_PIXELS)` with integer division before `ceil`, likely truncation bug.
  - Function mutates incoming `pPipeDesc` fields (`top_is_reference`, `bottom_is_reference`, FOC list) during conversion.
- **Study notes**: The most fragile areas are reference list validity rules and field-picture handling; debug logging here is extensive and practical for DPB issues.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec_h264.h`
- **Purpose**: H.264 DXVA constants, packed struct definitions, and helper declarations.
- **Important symbols/config**:
  - Invalid markers: `DXVA_H264_INVALID_PICTURE_INDEX (0x7F)`, `DXVA_H264_INVALID_PICTURE_ENTRY_VALUE (0xFF)`
  - Start code constants (`0x000001`, 24 bits)
  - Packed DXVA structs: `DXVA_PicEntry_H264`, `DXVA_PicParams_H264`, `DXVA_Qmatrix_H264`, `DXVA_Slice_H264_Short`
- **Dependencies**: `d3d12_video_types.h`.
- **Integration role**: Defines binary payload contract consumed by H.264 conversion and by generic decode submission.
- **Risks**:
  - Strict struct packing/bitfield semantics must match DXVA exactly.
- **Study notes**: Distinguish invalid `Index7Bits` vs invalid full `bPicEntry`; both are used differently across paths.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec_hevc.cpp`
- **Purpose**: HEVC-specific DXVA picture/slice/qmatrix conversion, DPB active reference refresh, and reference transition preparation.
- **Important symbols/config**:
  - `d3d12_video_decoder_dxva_picparams_from_pipe_picparams_hevc`
  - `d3d12_video_decoder_prepare_dxva_slices_control_hevc`
  - `d3d12_video_decoder_dxva_qmatrix_from_pipe_picparams_hevc`
  - `d3d12_video_decoder_refresh_dpb_active_references_hevc`
- **Dependencies**: HEVC pipe descriptors (`pipe_h265_*`), DXVA HEVC types, DPB manager, D3D12 resource accessors.
- **Integration role**: HEVC branch for per-frame metadata synthesis, RPS/POC transfer, and reference-slot remapping used by the common submit path.
- **Risks**:
  - Slice offset accumulation logic is subtle and easy to break across frontends with different offset conventions.
  - Relies on `slice_info_present`; unsupported path hard-fails via `UNREACHABLE`.
- **Study notes**: Focus on RPS (`RefPicSet*`) and `RefPicList` consistency; this is where most decode-reference correctness issues surface.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec_hevc.h`
- **Purpose**: HEVC DXVA constants/structs and HEVC helper API declarations.
- **Important symbols/config**:
  - Invalid markers (`DXVA_HEVC_INVALID_PICTURE_INDEX`, `DXVA_HEVC_INVALID_PICTURE_ENTRY_VALUE`)
  - `DXVA_RPS_COUNT = 8`
  - Packed structs: `DXVA_PicEntry_HEVC`, `DXVA_PicParams_HEVC`, `DXVA_Qmatrix_HEVC`, `DXVA_Slice_HEVC_Short`, `DXVA_Status_HEVC`
  - `static_assert` guards for RPS array sizes
- **Dependencies**: `d3d12_video_types.h`.
- **Integration role**: Defines the HEVC payload schema used by `*_hevc.cpp` and generic decode argument assembly.
- **Risks**:
  - Dense bitfields + packed layout are brittle; any member change is high risk for ABI mismatch.
- **Study notes**: `RefPicList[15]` and RPS arrays are central to understanding HEVC DPB mapping in this backend.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec_references_mgr.cpp`
- **Purpose**: Decoder Picture Buffer (DPB) reference manager implementation; maps codec-level reference indices to concrete D3D12 resources/subresources and controls reference allocation lifetime.
- **Important symbols/config**:
  - `GetInvalidReferenceIndex` (per-codec invalid sentinel selection)
  - `store_future_reference`, `update_entry`, `find_remapped_index`
  - `mark_all_references_as_unused`, `mark_reference_in_use`, `release_unused_references_texture_memory`
  - Output selectors: `get_current_frame_decode_output_texture`, `get_reference_only_output`
  - Reference frame export: `get_current_reference_frames`
- **Dependencies**: codec headers for invalid constants, storage managers (`d3d12_texture_array_dpb_manager` / `d3d12_array_of_textures_dpb_manager`), D3D12 screen/resource/video-buffer abstractions.
- **Integration role**: Shared stateful bridge between codec-specific ref lists and actual GPU decode reference objects; critical for re-use, eviction, and decode/write/read barrier planning.
- **Risks**:
  - Correctness depends on `m_DecodeTargetToOriginalIndex7Bits` consistency; stale mapping can corrupt ref remap.
  - Eviction path asserts mapping presence before erase; unexpected divergence would hard-fail.
  - `update_entry` treats current output index as invalid ref for decode-read transition, which is intentional but subtle.
- **Study notes**: This file is the key to understanding why decode sometimes copies vs reuses resources and how ref-only/array-of-textures modes alter lifetime behavior.

