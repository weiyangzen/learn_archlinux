# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc.cpp/chunk-5eb1555ff4e5-00001-of-00002_research.md` |
| 2 | 262144-297160 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc.cpp/chunk-5eb1555ff4e5-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5eb1555ff4e5-00001-of-00002`

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc.cpp` (CHUNK `chunk-5eb1555ff4e5-00001-of-00002`)

### Purpose
This chunk implements the core of Gallium’s D3D12 video encode session lifecycle: setup, per-frame reconfiguration, command recording/submission, capability negotiation, metadata/slice feedback, and cleanup. It is the central codec-agnostic controller that delegates codec specifics to H.264/HEVC/AV1 helpers.

### Important symbols and configuration
- `d3d12_video_encoder_create_encoder`, `..._destroy`, `..._begin_frame`, `..._encode_bitstream_impl`, `..._flush`, `..._get_feedback`: main frontend `pipe_video_codec` entrypoints.
- Ring-buffer indexing:
- `d3d12_video_encoder_pool_current_index` uses `m_fenceValue % m_MaxQueueAsyncDepth`.
- `d3d12_video_encoder_metadata_current_index` uses `m_fenceValue % m_MaxMetadataBuffersCount`.
- Capability/reconfig path:
- `d3d12_video_encoder_update_current_encoder_config_state`
- `d3d12_video_encoder_reconfigure_encoder_objects`
- `d3d12_video_encoder_query_d3d12_driver_caps`
- `d3d12_video_encoder_negotiate_requested_features_and_d3d12_driver_caps`
- Optional feature state wiring:
- Dirty regions (`d3d12_video_encoder_update_dirty_rects`)
- Motion vectors / move rects (`..._update_move_rects`)
- QP maps / ROI (`..._update_qpmap_input`)
- Two-pass frame analysis (`..._initialize_two_pass`, `..._update_two_pass_frame_settings`)
- Compile-time codec gating via `#if VIDEO_CODEC_H264ENC`, `...H265...`, `...AV1...`.
- Runtime codec switching via `u_reduce_video_profile(...)`.
- D3D12 API level fallbacks:
- `CheckFeatureSupport` tries `SUPPORT2 -> SUPPORT1 -> SUPPORT`.
- Uses newer `ID3D12VideoEncodeCommandList4` / `EncodeFrame1` when available, legacy path otherwise.
- Driver-specific workaround:
- Intel vendor id `0x8086` may force-enable RC reconfig behavior via `driver_workarounds`.

### Dependencies
- Gallium/Mesa core: `pipe_video_codec`, `pipe_picture_desc`, `pipe_video_buffer`, fences, context flush.
- D3D12 video interfaces: `ID3D12VideoDevice`, `ID3D12VideoDevice4`, encoder/heap/command lists, feature queries.
- Internal managers/builders:
- DPB storage managers (`texture_array` vs `array_of_textures`)
- codec reference managers (`..._references_manager_h264/hevc/av1`)
- bitstream builders (`..._bitstream_builder_*`)
- Residency and interop helpers (`d3d12_residency.h`, fence wrappers).

### Integration role
- Bridges Gallium encode API to D3D12 video encode execution.
- Owns command queues (encode + resolve), allocator pools, per-frame metadata buffers, and synchronization fences.
- Negotiates requested encode features against driver support, then mutates config to supported fallback behavior instead of hard-failing when possible.
- Tracks DPB/reference state and per-frame picture control snapshots for later feedback and post-processing.
- Integrates optional per-slice notifications and optional output stats maps (QP/SATD/RC bits/PSNR).

### Risks and edge cases
- Heavy reliance on `assert(false)` for many error paths; behavior differs between debug/release.
- Ring-buffer overwrite risk if app delays `get_feedback` beyond `m_MaxMetadataBuffersCount`.
- Feature fallback can silently degrade requested behavior (VBV, max frame size, QP range, delta QP, quality-vs-speed, slice mode).
- `memcmp` dirty-region descriptor comparison may be brittle if structures contain pointer/opaque fields with nonsemantic differences.
- Sliced-fence reuse logic is complex; stale fence/event handling is explicitly worked around and is a maintenance hotspot.
- Max bitstream size is heuristic/clamped (`256KB..20MB`), which may under/over-provision for unusual workloads.
- This chunk ends mid-function (`d3d12_video_encoder_get_feedback`) during slice-header repack flow; full correctness requires the second chunk.

### Study notes
- Read in this order for control flow: `create_encoder` -> `begin_frame` -> `reconfigure_session` -> `encode_bitstream_impl` -> `flush` -> `get_feedback`.
- Cross-check codec-specific behavior in `d3d12_video_enc_h264.cpp`, `..._hevc.cpp`, `..._av1.cpp`.
- Track versioned D3D12 paths (`legacy` vs `CommandList4`) because feature availability changes argument structures and metadata handling.
- Follow the fence timeline (`m_fenceValue`, `m_LastSliceFenceValue`, pool slot fences) to understand async depth and slot reuse safety.

### Chunk 2: `chunk-5eb1555ff4e5-00002-of-00002`

## Chunk Notes: `d3d12_video_enc.cpp` (partial, bytes 262144-297160)

### Purpose
This chunk covers the encoder “post-submit” path: repacking slice headers/NALs into output buffers, extracting/normalizing D3D12 encode metadata, finalizing frame submission, header export, ROI QP map generation, and fence utilities. It is mainly the bridge between GPU-produced bitstream metadata and Gallium `pipe_video_codec` feedback semantics.

### Important Symbols and Configuration
- `d3d12_video_encoder_get_feedback` (tail shown):
  - Rebuilds final bitstream layout by copying slice NAL headers + slice payloads into `m_SliceHeaderRepackBuffer`, then back into `comp_bit_destinations[0]`.
  - Populates `pipe_enc_feedback_metadata` fields:
    - `codec_unit_metadata[]` offsets/sizes/flags
    - `encode_result` overflow/failure flags
    - `average_frame_qp`
    - `present_metadata` bitmask
- `d3d12_video_encoder_extract_encode_metadata(...)`:
  - Maps `EncodedBitstreamResolvedMetadata.spBuffer` (readback heap), parses `D3D12_VIDEO_ENCODER_OUTPUT_METADATA`, and derives per-subregion metadata.
  - Handles both notification modes:
    - `FULL_FRAME`: reads `D3D12_VIDEO_ENCODER_FRAME_SUBREGION_METADATA[]` directly.
    - `SUBREGIONS`: queries slice codec-unit locations via `d3d12_video_encoder_get_slice_bitstream_data`.
  - AUTO slice layout path waits on last-slice fence and counts signaled subregion fences.
- `d3d12_video_encoder_end_frame(...)`:
  - Validates inflight encode status, signals DPB manager `end_frame()`, snapshots encoder/heap/reference objects into inflight pool, sets `m_bPendingWorkNotFlushed`, exports `out_fence`.
- `d3d12_video_encoder_get_encode_headers(...)`:
  - H.264/H.265 only; updates config, ensures bitstream builder exists, forces sequence-header dirty flag, builds pre-encode headers, copies into caller buffer.
- `d3d12_video_encoder_update_picparams_region_of_interest_qpmap<T>(...)`:
  - Builds per-block QP delta map from ROI regions with clamping and reverse-order overwrite priority.
- Fence helpers:
  - `d3d12_video_encoder_fence_wait(...)` returns `1` completed / `0` in-progress per `pipe_video_codec` convention.
  - `d3d12_video_encoder_get_last_slice_completion_fence(...)` fetches frame’s last-slice fence from metadata ring.

### Dependencies
- Gallium/pipe interfaces:
  - `pipe_context->resource_copy_region`, `flush`
  - `pipe_video_codec` feedback/fence contracts
  - `codec_unit_location_t` and codec-unit flags
- D3D12 video types and metadata layouts:
  - `D3D12_VIDEO_ENCODER_OUTPUT_METADATA`
  - `D3D12_VIDEO_ENCODER_FRAME_SUBREGION_METADATA`
  - compressed bitstream notification modes/layout modes
- Driver helpers/utilities:
  - `d3d12_fence_finish`, `d3d12_fence_reference`
  - profile reduction and codec-specific bitstream/header builders
  - AV1-specific post-encode path hooks

### Integration Role
This code converts low-level D3D12 encode outputs into stable frontend-visible metadata and bitstream layout, while maintaining ring-buffered per-frame metadata/fence tracking. It is a critical compatibility layer between D3D12 encoder behavior (slice/full-frame notification variants) and Mesa Gallium’s generic encode API expectations.

### Risks and Edge Cases
- Heavy synchronous waits (`fence_finish` after copy/flush; AUTO-slice waits) can stall CPU/GPU.
- Safety depends on runtime checks plus `assert`; release builds may rely only on error paths.
- Multiple `uint64_t` to `unsigned int` casts for sizes/offsets can truncate on very large buffers.
- SUBREGIONS path assumes “slice NAL is latest NAL” in unit list; codec/driver changes could break this assumption.
- AUTO-slice detection counts contiguous signaled fences until first unsignaled; non-contiguous signaling patterns could undercount.
- Ring-buffer validity check depends on `(m_fenceValue - requested_metadata_fence)` math; wrap/ordering assumptions are important.

### Study Notes
- Compare this chunk with earlier submission code to confirm how `preEncodeGeneratedHeadersByteSize`/padding are produced and why repacking is needed.
- Verify whether all paths set `encode_result` consistently before early returns.
- Review AV1-specific helpers referenced here to understand cross-codec divergence.
- Check how `expected_max_slice_size`/`expected_max_frame_size` are configured upstream, since overflow flags are surfaced here.
