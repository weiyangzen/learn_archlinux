# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_references_manager_av1.cpp

Source group: `group-021021-e8ac3c4c74e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_bitstream_builder_av1.cpp`
- **Purpose:** Serializes AV1 OBUs for encoder headers (`temporal delimiter`, `sequence header`, `frame header`, `tile group header`) and computes tile-group payload size from encode metadata.
- **Important symbols/config:** `write_obu_header`, `write_seq_data`, `write_pic_data`, `write_frame_header`, `calculate_tile_group_obu_size`; fixed `frame_width_bits_minus_1/frame_height_bits_minus_1 = 15`; LEB128 size encoding via `pack_obu_header_size`.
- **Dependencies:** `d3d12_video_encoder_bitstream` bit writer APIs (`put_bits`, `put_ns_bits`, `put_su_bits`, `put_trailing_bits`, `put_aligning_bits`, `append_byte_stream`); D3D12 AV1 picture/sequence control structs and enums.
- **Integration role:** Converts D3D12 AV1 control state into bytestream headers that are prepended/combined with hardware-produced tile data.
- **Risks:** Skip-mode code appears to pass `static_cast<uint8_t>(enable_order_hint) < 0` into `get_relative_dist` in some calls (effectively `false`), likely breaking skip-mode eligibility logic; `write_frame_size_with_refs` hardwires `found_ref=false` and emits all-zero `found_ref` flags; many AV1 features are hard-disabled (film grain, global motion, monochrome, timing info), reducing compatibility; `operating_point_idc` low-bit mask uses `0x9f` while writing 4 bits (looks suspicious); `pParsedMetadata` is unused in tile size calculation.
- **Study notes:** Trace call chain `write_frame_header -> write_pic_data` for most syntax decisions; validate generated syntax against AV1 spec sections for `uncompressed_header`, tile syntax, and OBU size/alignment rules.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_bitstream_builder_av1.h`
- **Purpose:** Declares AV1 bitstream builder class plus local AV1 helper types used to map D3D12 controls to bitstream fields.
- **Important symbols/config:** `av1_obutype_t`, `av1_seq_header_t`, `av1_pic_header_t`, `av1_tile_group_t`; builder APIs `write_sequence_header`, `write_frame_header`, `calculate_tile_group_obu_size`; constants `c_DefaultBitstreamBufSize=1024`, `frame_width_bits_minus_1=15`, `frame_height_bits_minus_1=15`.
- **Dependencies:** `d3d12_video_encoder_bitstream_builder_interface`, `d3d12_video_encoder_bitstream`, and many D3D12 AV1 codec structs/enums.
- **Integration role:** Interface contract consumed by higher-level AV1 encode path; carries both public APIs and private serialization helpers.
- **Risks:** Header codifies several “defaulted/unsupported” behaviors (commented fields), so feature expansion requires synchronized changes in both struct population and serializer logic.
- **Study notes:** Treat `av1_pic_header_t` as the canonical field inventory for `write_pic_data`; many fields are pass-through from D3D12 controls.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_bitstream_builder_h264.cpp`
- **Purpose:** Builds H.264 SPS/PPS model structs from Gallium + D3D12 settings and delegates NAL byte emission to the H.264 NAL writer.
- **Important symbols/config:** `build_sps`, `build_pps`, `write_aud`, `write_sei_messages`, `write_slice_svc_prefix`; VUI fields are copied from `pipe_h264_enc_seq_param`; 8-bit vs 10-bit inferred from `DXGI_FORMAT_NV12`/`P010`.
- **Dependencies:** `d3d12_video_nalu_writer_h264`, `u_get_h264_profile_idc`, D3D12 H.264 codec config structs.
- **Integration role:** Mid-layer adapter between runtime encode config and raw NAL serialization.
- **Risks:** `Convert12ToSpecH264Profiles` appears unused; several SPS fields are policy-fixed (e.g., progressive only, no interlace); `codecConfig` is passed to `build_sps` but not materially used in shown SPS construction.
- **Study notes:** Compare `build_sps/build_pps` field defaults with `d3d12_video_nalu_writer_h264::write_*_bytes` to ensure syntax and assumptions stay aligned.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_bitstream_builder_h264.h`
- **Purpose:** Declares H.264 bitstream builder API and caches for active SPS/PPS.
- **Important symbols/config:** Public builders for SPS/PPS and misc NALs (`AUD`, `SEI`, EOS/EOSTREAM, SVC prefix); `m_h264Encoder`; getters/setters for `m_activeSPSStructure`/`m_activePPSStructure`.
- **Dependencies:** `d3d12_video_encoder_nalu_writer_h264.h`, base builder interface.
- **Integration role:** Entry point used by encoder control flow to emit H.264 headers/control NALs and keep active parameter set state.
- **Risks:** Active SPS/PPS are not automatically updated by `build_sps/build_pps` in shown code; callers must invoke setters consistently.
- **Study notes:** Verify call sites use `set_active_*` after rebuilds to avoid stale active-state usage.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_bitstream_builder_hevc.cpp`
- **Purpose:** Builds HEVC VPS/SPS/PPS structs from D3D12 + Gallium encode config and writes them via HEVC NAL writer; also includes level/profile/CU/TU conversion helpers.
- **Important symbols/config:** `build_vps`, `build_sps`, `build_pps`; `init_profile_tier_level`; conversion helpers for levels and CU/TU sizes; format-dependent chroma/bit-depth mapping.
- **Dependencies:** `d3d12_video_nalu_writer_hevc`, D3D12 HEVC profile/level/config structs, `pipe_h265_enc_*` params.
- **Integration role:** Policy/translation layer that chooses syntax defaults and populates HEVC structs for serialization.
- **Risks:** Heavy reliance on hardcoded defaults (e.g., no tile use in PPS, no short-term RPS in SPS, limited tool enablement); conversion functions use strict enum coverage with `UNREACHABLE` on unknown values; assumes power-of-two CU/TU sizes for `log2`.
- **Study notes:** Check consistency between builder defaults and hardware capabilities advertised elsewhere; inspect whether chosen defaults are intentional constraints vs missing features.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_bitstream_builder_hevc.h`
- **Purpose:** Declares HEVC builder APIs, debug printers, active VPS/SPS/PPS state, and PTL helper.
- **Important symbols/config:** `build_vps/build_sps/build_pps`, `write_aud`, EOS/EOSTREAM writers, `get_active_*` / `set_active_*`.
- **Dependencies:** `d3d12_video_encoder_nalu_writer_hevc.h`, base builder interface.
- **Integration role:** Public API surface for HEVC header/control NAL generation in D3D12 encoder path.
- **Risks:** Same state-management caveat as H.264: active sets rely on caller discipline.
- **Study notes:** Use this as the main map of HEVC builder capabilities before drilling into serialization internals.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_nalu_writer_h264.cpp`
- **Purpose:** Serializes H.264 RBSP syntax (SPS/PPS/SEI/AUD/etc.), wraps into Annex-B NAL units, and copies bytes into destination vectors.
- **Important symbols/config:** `write_sps_bytes`, `write_pps_bytes`, `write_hrd`, `wrap_rbsp_into_nalu`, `rbsp_trailing`, `write_sei_nalu`; preallocated buffers `m_rbsp_buffer`, `m_nalu_buffer`.
- **Dependencies:** `d3d12_video_encoder_bitstream` bit writer (Exp-Golomb, start-code prevention), H.264 structs/enums from header.
- **Integration role:** Low-level byte emitter used by H.264 bitstream builder.
- **Risks:** Only SEI payload type implemented is `H264_SEI_SCALABILITY_INFO` (others assert); fixed `MAX_COMPRESSED_NALU` may constrain large payloads; correctness depends on callers providing spec-valid ranges for array-indexed fields (e.g., HRD counts).
- **Study notes:** Validate start-code-prevention path (`append_byte_stream` vs byte-by-byte copy) when debugging interoperability issues.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_nalu_writer_h264.h`
- **Purpose:** Defines H.264 NAL/SEI/SPS/PPS/VUI/HRD data structures and H.264 NAL writer interface.
- **Important symbols/config:** `H264_NALU_TYPE`, `H264_SPS`, `H264_PPS`, `H264_VUI_PARAMS`, `H264_HRD_PARAMS`, `H264_SEI_MESSAGE`, `MAX_COMPRESSED_NALU`.
- **Dependencies:** `d3d12_video_encoder_bitstream.h`.
- **Integration role:** Shared schema between H.264 builder and writer; centralizes syntax model and writer API.
- **Risks:** Large static arrays (e.g., SEI temporal_id[2048], HRD arrays) require strict bounds discipline at population sites.
- **Study notes:** Useful reference for which H.264 syntax elements are modeled vs intentionally omitted.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_nalu_writer_hevc.cpp`
- **Purpose:** Serializes HEVC VPS/SPS/PPS/AUD/EOS/EOB RBSP, wraps into Annex-B NAL units, and writes to output vectors.
- **Important symbols/config:** `generic_write_bytes`, `write_bytes_from_struct`, `write_vps_bytes`, `write_sps_bytes`, `write_pps_bytes`, `write_profile_tier_level`, `write_rps`.
- **Dependencies:** `d3d12_video_encoder_bitstream`, HEVC syntax structs from header.
- **Integration role:** Core HEVC byte emission backend called by HEVC builder.
- **Risks:** SPS VUI fields are emitted even if `vui_parameters_present_flag` is 0 (potential bitstream mismatch); HRD in VUI is intentionally unimplemented (`assert(...==0)` then forces 0); dispatch via `void*` assumes struct begins with `HEVCNaluHeader`; partial VPS signaling (timing/extension mostly defaulted).
- **Study notes:** Start troubleshooting HEVC conformance with `write_sps_bytes` conditional syntax paths and PTL encoding.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_nalu_writer_hevc.h`
- **Purpose:** Declares HEVC syntax enums/structs and HEVC NAL writer API.
- **Important symbols/config:** `HEVCNaluType`, `HEVCProfileTierLevel`, `HevcVideoParameterSet`, `HevcSeqParameterSet`, `HevcPicParameterSet`, `HEVCReferencePictureSet`, `HEVCVideoUsabilityInfo`, `MAX_COMPRESSED_NALU`.
- **Dependencies:** `d3d12_video_encoder_bitstream.h`, D3D12 frame-type enums.
- **Integration role:** Type system and API contract for HEVC parameter/NAL generation used by both builder and writer.
- **Risks:** Very broad struct surface with many optional fields; unsupported syntax elements can look “available” in type definitions but still be unimplemented in writer.
- **Study notes:** Cross-check this header with `write_*_bytes` to distinguish modeled vs actually serialized fields.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_references_manager.h`
- **Purpose:** Defines codec-agnostic reference manager interface for encode frame lifecycle.
- **Important symbols/config:** `begin_frame`, `end_frame`, recon allocation getter, picture-control-data export, current-reference-frame export.
- **Dependencies:** `d3d12_video_types.h`, `pipe_picture_desc`.
- **Integration role:** Abstraction boundary enabling per-codec reference/DPB strategies behind a uniform API.
- **Risks:** `begin_frame` accepts `pipe_picture_desc*` but interface does not constrain its usage; implementations may ignore or require it.
- **Study notes:** Use as contract checklist when reviewing AV1/H264/HEVC reference manager implementations.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_references_manager_av1.cpp`
- **Purpose:** Implements AV1 reference/DPB management with a virtual-DPB-to-physical-allocation mapping and refresh-flag driven slot updates.
- **Important symbols/config:** `clear_dpb`, `begin_frame`, `end_frame`, `get_current_frame_picture_control_data`, `refresh_dpb_slots_with_current_frame_reconpic`; constants `NUM_REF_FRAMES=8`, `REFS_PER_FRAME=7`.
- **Dependencies:** AV1 picture control structs, `d3d12_video_dpb_storage_manager_interface`, debug helpers, D3D12 encode reference frame descriptors.
- **Integration role:** Supplies current reconstructed output allocation and packed AV1 reference descriptors to D3D12 encode submission.
- **Risks:** Complex eviction/index-shift logic in `refresh_dpb_slots_with_current_frame_reconpic` is correctness-sensitive; `begin_frame`’s `picture` argument is unused in shown code; non-inter/switch frames forcibly zero `ReferenceIndices`, masking caller mistakes.
- **Study notes:** When debugging ref issues, inspect virtual slot refcounts vs physical storage refcounts and refresh flag transitions per frame.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_references_manager_av1.h`
- **Purpose:** Declares AV1-specific reference manager implementation and internal state.
- **Important symbols/config:** Virtual DPB storage struct (`pVirtualDPBEntries` + current recon texture), public lifecycle APIs implementing interface, DPB refresh helpers.
- **Dependencies:** base references manager interface, DPB storage manager, AV1 D3D12 types.
- **Integration role:** Concrete AV1 backend plugged into generic encode flow for reference management.
- **Risks:** Hardcoded AV1 frame/reference constants and private-state coupling to DPB storage assumptions require synchronized updates if AV1 reference model handling changes.
- **Study notes:** Header is a good map for the AV1 manager’s state machine: `begin_frame` capture, `get_current_frame_picture_control_data` export, `end_frame` commit/refresh.

