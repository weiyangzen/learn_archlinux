# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dpb_storage_manager.h

Source group: `group-021019-9ddf1878c9aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec_references_mgr.h`

**Purpose**
- Declares `d3d12_video_decoder_references_manager`, the decode-side DPB/reference index manager for D3D12 video decode.
- Handles remapping between codec-facing `Index7Bits` values and actual D3D12 DPB slots/resources.

**Important symbols / configuration**
- `m_upD3D12TexturesStorageManager`: backend storage strategy (`array texture` vs `array-of-textures` / reference-only).
- `m_referenceDXVAIndices` (`ReferenceData{originalIndex,fUsed}`): tracks active mapping and eviction state.
- `m_DecodeTargetToOriginalIndex7Bits`: persistent map from `pipe_video_buffer*` to 7-bit indices.
- Template APIs:
  - `update_entries` / `update_entries_av1`: remap entries and emit needed `D3D12_RESOURCE_BARRIER`s.
  - `mark_references_in_use` / `_av1`: usage marking for GC.
- Index allocator: `get_unused_index7bits()` scans `[0..126]`; asserts when exhausted.

**Dependencies**
- D3D12 types/resources/barriers (`ID3D12Resource`, `ID3D12VideoDecoderHeap`, `D3D12_RESOURCE_BARRIER`).
- DPB storage interface (`d3d12_video_dpb_storage_manager_interface`).
- Format plane metadata via `D3D12_FEATURE_DATA_FORMAT_INFO`.

**Integration role**
- Called by codec-specific decode paths (VP9/AV1/etc.) before submitting decode commands.
- Centralizes resource-state transitions to `VIDEO_DECODE_READ` and output reference handling.

**Risks**
- Pointer-keyed map (`pipe_video_buffer*`) assumes stable object lifetime; stale pointers could corrupt mapping.
- Transition code assumes `COMMON -> VIDEO_DECODE_READ`; incorrect prior state tracking can produce invalid barriers.
- 7-bit index pool hard-limits to 127 entries and hard-asserts on overflow.
- AV1 template cast path (`picEntry = static_cast<T>(update_entry(...))`) depends on caller type compatibility.

**Study notes**
- Follow `update_entry`, `store_future_reference`, and `find_remapped_index` definitions in `.cpp` to complete lifecycle understanding.
- Verify where `m_formatInfo` is populated (constructor) for correct plane transition count.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec_vp9.cpp`

**Purpose**
- Implements VP9 decode plumbing: DXVA picparam conversion, DPB reference refresh/remap, slice-control packing, and transition prep.

**Important symbols / behavior**
- `d3d12_video_decoder_refresh_dpb_active_references_vp9`:
  - Maps `ref_frame_map`/`frame_refs` through DPB manager index map.
  - Marks used references and releases unused allocations.
- `d3d12_video_decoder_get_frame_info_vp9`: reports dimensions and DPB requirement (`8 refs + current`).
- `d3d12_video_decoder_prepare_current_frame_references_vp9`:
  - Stores current frame as future reference.
  - Remaps `frame_refs` + `ref_frame_map`.
  - Submits barriers and schedules reverse transitions.
- `d3d12_video_decoder_prepare_dxva_slices_control_vp9`:
  - Converts Gallium slice placement flags to `DXVA_Slice_VPx_Short::wBadSliceChopping`.
- `d3d12_video_decoder_dxva_picparams_from_pipe_picparams_vp9`:
  - Builds packed DXVA VP9 structure from `pipe_vp9_picture_desc`.

**Dependencies**
- Uses VP9 DXVA structs from `d3d12_video_dec_vp9.h`.
- Depends on decoder core state (`m_spDPBManager`, command list, transitions vectors, fence value).
- Consumes Gallium `pipe_vp9_picture_desc`.

**Integration role**
- Codec-specific bridge between Gallium VA-style VP9 params and D3D12 DXVA decode submission format.
- Feeds DPB manager with per-frame live reference set.

**Risks**
- `uv_dc_delta_q` / `uv_ac_delta_q` assignment appears swapped in conversion (`uv_dc <- uv_ac`, `uv_ac <- uv_dc`); verify intent vs spec.
- Heavy debug logging can be noisy/perf-costly if enabled.
- `slice_info_present` hard requirement; unsupported inputs trigger `UNREACHABLE`.

**Study notes**
- Cross-check VP9 bitfield packing with DXVA spec docs to validate flag positions.
- Confirm whether double `update_entries` calls (frame refs + ref map) are required by downstream decode path.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dec_vp9.h`

**Purpose**
- Declares VP9 DXVA wire structs and VP9 decode helper APIs for D3D12 backend.

**Important symbols / configuration**
- Constants:
  - `DXVA_VP9_INVALID_PICTURE_INDEX = 0x7F`
  - `DXVA_VP9_INVALID_PICTURE_ENTRY = 0xFF`
- Packed structs (`#pragma pack(push,1)`):
  - `DXVA_PicEntry_VPx`
  - `DXVA_segmentation_VP9`
  - `DXVA_PicParams_VP9`
  - `DXVA_Slice_VPx_Short`
- Function API for VP9 frame prep, DPB refresh, picparam conversion, slice control, and logging.

**Dependencies**
- `d3d12_video_types.h` and decoder definitions (`struct d3d12_video_decoder`, Gallium pipe descriptors).

**Integration role**
- Contract shared between VP9 decode implementation (`.cpp`) and broader decoder framework.

**Risks**
- Packed bitfields are ABI-sensitive; compiler/endianness assumptions matter.
- Any divergence from Microsoft DXVA layout breaks hardware decode interoperability.

**Study notes**
- Keep this header aligned with Windows DXVA VP9 definitions during upgrades.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_dpb_storage_manager.h`

**Purpose**
- Defines abstract interface for decoded-picture-buffer storage and allocation tracking.

**Important symbols**
- `d3d12_video_reconstructed_picture`: `{resource, subresource, heap}` triple.
- `d3d12_video_reference_frames`: arrays returned to D3D12 decode/encode APIs.
- `d3d12_video_dpb_storage_manager_interface`:
  - DPB ops: insert/get/assign/remove/clear.
  - Allocation pool ops: get new tracked allocation, untrack, query tracked/in-use counts.
  - Snapshot API: `get_current_reference_frames()`.

**Dependencies**
- D3D12 COM resource types and generic `IUnknown` heap handle abstraction.

**Integration role**
- Shared backend abstraction used by both decoder and encoder reference managers.
- Enables pluggable storage strategies without changing codec logic.

**Risks**
- Ownership semantics are implicit; callers must pair tracking/untracking correctly.
- Interface allows mixed tracked/untracked resources, raising lifetime/aliasing complexity.

**Study notes**
- Review concrete implementations to understand pool reuse policy and thread-safety guarantees.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc.h`

**Purpose**
- Primary encoder-side public/internal header for D3D12 Gallium video encode pipeline.

**Important symbols / configuration**
- Pipe interface entry points: create/destroy/begin/end/encode/get_feedback/flush/fence.
- Dirty-flag system: `d3d12_video_encoder_config_dirty_flags` controls reconfiguration granularity.
- Core state structs:
  - `D3D12EncodeCapabilities`
  - `D3D12EncodeRateControlState` (`CompareEqual` helper)
  - `D3D12EncodeConfiguration` (codec/profile/level/RC/slices/GOP/pic params, ROI/QP maps, two-pass, stats resources)
  - `EncodedBitstreamResolvedMetadata` (async metadata snapshot + fences + post-encode packaging info)
  - `d3d12_video_encoder` (all D3D12 objects, pools, barriers, inflight resources)
- Extensive helper prototypes for caps negotiation, reconfigure, metadata extraction, slice math, DPB/ref tracking.

**Dependencies**
- D3D12 video encode interfaces (`ID3D12VideoEncoder*`, command lists, fences).
- Bitstream builders for H.264/HEVC/AV1.
- DPB/reference manager interfaces and Gallium pipe encode structs.

**Integration role**
- Hub contract tying Gallium encode API to D3D12 encode hardware workflows.
- Defines per-frame async bookkeeping model and state snapshot strategy.

**Risks**
- High state complexity + async queues increase risk of stale snapshot/state mismatch bugs.
- `memcmp` on large unions/structs can be fragile with padding/undefined bytes.
- Large per-frame vectors/buffers require careful reuse/lifetime management to avoid leaks/stalls.

**Study notes**
- Track call flow: `begin_frame -> update config/reconfigure -> encode -> resolve metadata -> get_feedback`.
- Map dirty flags to object recreation paths to reason about performance and correctness.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc_av1.cpp`

**Purpose**
- Implements AV1-specific encoder logic: config translation, capability negotiation, per-frame picture control, and post-encode bitstream construction.

**Important symbols / behavior**
- Rate control mapping:
  - `d3d12_video_encoder_update_current_rate_control_av1` maps PIPE RC modes to D3D12 CBR/VBR/QVBR/CQP, including VBV/QP range/max-frame-size/quality-vs-speed flags.
- AV1 config conversion and negotiation:
  - Profile/level/tier converters.
  - `d3d12_video_encoder_convert_av1_codec_configuration` sets feature flags, merges required caps, validates supported flags.
  - Tile negotiation handles VA 63/64 edge, uniform/configurable partition detection, and `CheckFeatureSupport`.
- Frame config update:
  - `d3d12_video_encoder_update_current_encoder_config_state_av1` sets dirty flags, format/resolution/profile/level/codec config/tiles/GOP/intra-refresh/motion precision, then validates support.
- Picture control generation:
  - `d3d12_video_encoder_update_current_frame_pic_params_info_av1` builds `D3D12_VIDEO_ENCODER_AV1_PICTURE_CONTROL_CODEC_DATA`, overrides required features, sets references, ROI/QP map pointers.
- Post-encode packaging:
  - `d3d12_video_encoder_build_post_encode_codec_bitstream_av1` parses resolved metadata, builds seq/pic OBUs, uploads tile-group payloads, handles `show_existing_frame`, and records per-unit sizes.
  - `upload_tile_group_obu` writes tile-group syntax and copies tile payload pieces GPU-to-GPU.

**Dependencies**
- Encoder core header/state (`d3d12_video_enc.h`), AV1 bitstream builder, Gallium resource mapping/copy helpers, D3D12 `CheckFeatureSupport`.
- AV1 syntax helper structs (`av1_seq_header_t`, `av1_pic_header_t`, tile group types).

**Integration role**
- Codec backend used by generic encode path in `d3d12_video_encoder` for AV1 sessions.
- Bridges VA/Gallium AV1 descriptors to D3D12 runtime requirements and output stream format.

**Risks**
- Many `assert(false)`/`UNREACHABLE` paths can hard-fail on unusual app/driver combinations (e.g., custom segmentation required).
- Bitstream assembly mixes CPU staging with queued GPU uploads; ordering relies on explicit flush/fence waits.
- Feature override logic is extensive; mismatched required/supported flags could silently force behavior changes.
- Potential maintenance hazard from repeated flag-handling boilerplate and duplicated patterns.

**Study notes**
- Verify end-to-end correctness around:
  - required feature overrides,
  - tile group size accounting (`pWrittenCodecUnitsSizes` consistency),
  - pending showable-frame list semantics across reordered playback.
- Useful test focus: odd tile layouts, non-show frames, CPU QP maps, drivers with strict required feature flags.

