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
