# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_bitstream_builder.h

Source group: `group-021020-4b56c5ca0f99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc_av1.h`
- **Purpose:** AV1 encoder-facing declarations for D3D12 Gallium backend: config update, per-frame pic params, post-encode bitstream assembly, tile-group OBU upload, DPB/reference bookkeeping.
- **Important symbols/config:**
  - `UNUSED_VIRTUAL_DPB_SLOT_PHYSICAL_INDEX = 0xFF` (D3D12-spec sentinel).
  - `d3d12_video_encoder_calculate_metadata_resolved_buffer_size_av1(...)`.
  - `d3d12_video_encoder_update_current_encoder_config_state_av1(...)`.
  - `upload_tile_group_obu(...)` with explicit tile/subregion metadata and output unit size tracking.
- **Dependencies:** `d3d12_video_types.h`, D3D12 AV1 structs (`D3D12_VIDEO_ENCODER_AV1_*`), Gallium types (`pipe_picture_desc`, `pipe_resource`), AV1 tile structures.
- **Integration role:** Public AV1 contract used by the core encoder flow (`config -> picture params -> metadata/bitstream packaging -> reference store`).
- **Risks:** Complex buffer-offset/size choreography in `upload_tile_group_obu` is error-prone; mismatched subregion metadata or tile size accounting can corrupt output bitstream units.
- **Study notes:** Read alongside AV1 implementation `.cpp` and the generic feedback/metadata resolution path to understand fence-associated metadata lifecycle.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc_h264.cpp`
- **Purpose:** Full H.264 encode-state orchestration for D3D12: rate control mapping, per-frame pic params, slice negotiation, GOP updates, capability negotiation, SPS/PPS/AUD/SEI construction.
- **Important symbols/config:**
  - `d3d12_video_encoder_update_current_rate_control_h264`: maps Gallium RC modes to D3D12 (`VBR/QVBR/CBR/CQP`), handles VBV/HRD/QP range/max AU size/quality-vs-speed.
  - `D3D12_VIDEO_ENC_CBR_FORCE_VBV_EQUAL_BITRATE` env-controlled behavior.
  - `d3d12_video_encoder_negotiate_current_h264_slices_configuration`: selects D3D12 subregion layout mode based on slice descriptors and HW support.
  - `d3d12_video_encoder_update_current_encoder_config_state_h264`: central dirty-flag and capability-query gate.
  - Header emission: `d3d12_video_encoder_build_codec_headers_h264`, `d3d12_video_encoder_needs_new_pps_h264`.
- **Dependencies:** `d3d12_video_enc.h`, `d3d12_video_enc_h264.h`, `util/u_video.h`, D3D12 device `CheckFeatureSupport`, DPB manager, H264 bitstream builder.
- **Integration role:** Codec-specific branch plugged into generic encoder pipeline; converts Gallium picture descriptors into D3D12 encode config/caps and final header bitstream units.
- **Risks:**
  - Heavy `memcmp`/state snapshot logic can miss semantic changes if structures contain padding/unstable fields.
  - Feature fallback sometimes “warn and disable,” sometimes hard-fail; behavior variance may surprise callers.
  - Multi-slice assumptions (uniform sizes, alignment constraints) may reject app patterns that are valid elsewhere.
- **Study notes:** Track how `m_ConfigDirtyFlags`, `effective_dirty_flags`, and cached capability reuse interact frame-to-frame; this is central for performance and correctness.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc_h264.h`
- **Purpose:** H.264 encoder public API for this driver module.
- **Important symbols/config:** Declares config-state update, RC update, slice/GOP negotiation, level/profile conversion hooks, pic-param update, header build, SVC prefix NAL build.
- **Dependencies:** `d3d12_video_types.h`, D3D12 and Gallium encode descriptor types.
- **Integration role:** Interface boundary between generic encoder core and H.264-specific implementation.
- **Risks:** Minimal in header itself; correctness depends on caller sequencing (state update before pic-param/header generation).
- **Study notes:** Use as call graph index while reading `d3d12_video_enc.cpp` dispatcher paths.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc_hevc.cpp`
- **Purpose:** HEVC counterpart to H.264 module: maps Gallium H.265 controls to D3D12 config/caps, builds VPS/SPS/PPS/AUD, manages slice layout and frame params.
- **Important symbols/config:**
  - `d3d12_video_encoder_update_current_rate_control_hevc`: RC mode mapping and per-layer config.
  - `d3d12_video_encoder_convert_hevc_codec_configuration`: computes CU/TU sizes, checks support, applies required/optional feature-flag negotiation.
  - `ConvertHEVCSupportFromProfile`: chooses support struct ABI (`HEVC` vs `HEVC1`) by profile.
  - `d3d12_video_encoder_update_current_frame_pic_params_info_hevc`: handles range-extension fields, reflist counting, QP map setup.
  - `d3d12_video_encoder_build_codec_headers_hevc`: conditional VPS/SPS/PPS regeneration with active-set tracking.
- **Dependencies:** Same core stack as H.264 plus HEVC bitstream builder/types, extensive D3D12 HEVC capability flags.
- **Integration role:** Codec-specific policy engine for HEVC encode sessions, including high-bitdepth/chroma format profile handling and capability-driven sanitization.
- **Risks:**
  - Many capability gates modify requested flags; mismatches between app intent and negotiated behavior are easy to miss.
  - Several invalid-capability paths use `assert(false)` after logging, risking debug-build aborts.
  - Complex profile-specific support-structure selection (`HEVC` vs `HEVC1`) is a compatibility hotspot.
- **Study notes:** Compare with H.264 module to isolate shared patterns vs HEVC-only complexity (range extensions, profile families, CU/TU constraints).

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_enc_hevc.h`
- **Purpose:** HEVC module API declarations.
- **Important symbols/config:** Declares state update, RC/slice/GOP functions, level conversion, codec config conversion, frame-pic update, header build, reflist counting helper.
- **Dependencies:** `d3d12_video_types.h`.
- **Integration role:** External interface consumed by generic encoder flow.
- **Risks:** API sequencing assumptions are implicit; misuse can produce stale capability/config state.
- **Study notes:** Use as checklist to map each declaration to `.cpp` implementation and call sites.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_bitstream.cpp`
- **Purpose:** Low-level bit writer used by codec bitstream builders (H.264/HEVC/AV1 components).
- **Important symbols/config:**
  - Core writer primitives: `put_bits`, `flush`, `append_byte_stream`.
  - Syntax encoders: `exp_Golomb_ue`, `exp_Golomb_se`, `put_su_bits`, `put_ns_bits`, `put_leb128_bytes`.
  - Start-code prevention: `write_byte_start_code_prevention`, toggled by `m_bPreventStartCode`.
  - Buffer management: external attach/setup vs internal allocation/reallocation and overflow signaling.
- **Dependencies:** `d3d12_video_encoder_bitstream.h`, `<climits>`, runtime asserts.
- **Integration role:** Shared serialization utility beneath codec-specific NAL/OBU emitters.
- **Risks:**
  - Caller must ensure alignment/flush discipline; misuse can leave partial words.
  - Overflow handling is stateful (`m_bBufferOverflow`) and can silently gate future writes.
  - Start-code prevention logic is byte-context sensitive; wrong toggle state can break elementary stream conformance.
- **Study notes:** Understand bit-endianness and `m_iBitsToGo` transitions before modifying any NAL/OBU writer.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_bitstream.h`
- **Purpose:** Class definition for the reusable bitstream writer.
- **Important symbols/config:**
  - Public API mirrors `.cpp` writer operations and syntax helpers.
  - Mutable state includes `m_bBufferOverflow` and `m_bAllowReallocate` (public), plus internal offset/word buffer.
  - Lookup table `m_iLog_2_N[256]` accelerates Exp-Golomb length computation.
- **Dependencies:** `d3d12_video_types.h`.
- **Integration role:** Contract consumed by higher-level codec bitstream builder classes.
- **Risks:** Public mutable flags permit external state manipulation; incorrect toggling can destabilize write behavior.
- **Study notes:** `clear()` resets offset to 0; when using attached external buffers, caller must handle desired starting offsets via `setup_bitstream`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_bitstream_builder.h`
- **Purpose:** Minimal interface root for codec-specific bitstream builders.
- **Important symbols/config:** `d3d12_video_bitstream_builder_interface` with virtual destructor only.
- **Dependencies:** `d3d12_video_types.h`.
- **Integration role:** Enables polymorphic storage (`m_upBitstreamBuilder`) in encoder core while actual behavior lives in codec-specific derived builders.
- **Risks:** Interface is intentionally empty; type safety relies on external dispatch/casts to concrete builders.
- **Study notes:** Inspect derived H.264/HEVC/AV1 builder headers for real serialization APIs and state.

