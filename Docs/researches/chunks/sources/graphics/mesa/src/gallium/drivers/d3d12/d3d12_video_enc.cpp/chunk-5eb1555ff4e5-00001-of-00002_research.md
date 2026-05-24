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
