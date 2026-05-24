# Research: sources/multimedia/ffmpeg/libavcodec/vulkan_encode_h264.c

Source group: `group-023401-023d0c64cbe5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/vulkan_encode.c`
- **Purpose**: Generic Vulkan video-encode backend shared by codec-specific frontends (AV1/H.264/H.265). Handles device/caps probing, session setup, DPB allocation, per-frame command submission, query readback, packet assembly, and teardown.
- **Important symbols/config**:
  - `FFVulkanEncodeContext`, `FFVulkanEncodePicture`, `ff_vulkan_encode_init()`, `ff_vulkan_encode_receive_packet()`, `ff_vulkan_encode_uninit()`.
  - Per-picture flow hooks: `vulkan_encode_init/issue/output/free` via `vulkan_base_encode_ops`.
  - RC auto-selection in `init_rc()` using `opts.rc_mode`, `bit_rate`, `global_quality`, and explicit `qp`.
  - Requires Vulkan feedback flags: `BUFFER_OFFSET` + `BYTES_WRITTEN`.
- **Dependencies**:
  - FFmpeg HW base encode (`hw_base_encode`), Vulkan helpers (`ff_vk_*`, `ff_vk_video_common_*`), AVHWFrames/AVVkFrame abstractions.
  - Codec-specific callbacks (`FFVulkanCodec`) for profile/pic params/header writing.
- **Integration role**:
  - Central execution engine; codec files only fill codec-specific Vulkan std structs and bitstream units.
  - Bridges FFmpeg encoder API to Vulkan video commands (`CmdBeginVideoCodingKHR`, `CmdEncodeVideoKHR`).
- **Risks / caveats**:
  - Many `av_assert0` guards (e.g., DPB slot allocation) can hard-abort on unexpected driver/runtime states.
  - Non-coherent memory path calls `FlushMappedMemoryRanges` after GPU writes; readback usually expects invalidate semantics, so this area is sensitive.
  - In the coded-size range check, error text appears to print min extent as “max” (diagnostic confusion risk).
- **Study notes**:
  - Start from `ff_vulkan_encode_init()` and `vulkan_encode_issue()` to understand lifecycle.
  - Track `encode_info.dstBufferOffset/Range` logic; headers + filler alignment are critical for valid bitstreams.
  - Follow `prev_buf_ref` path for AV1-style non-independent frame packet stitching.

---

### `sources/multimedia/ffmpeg/libavcodec/vulkan_encode.h`
- **Purpose**: Shared interface/ABI for Vulkan encoders: common context, per-picture state, codec callback vtable, and user options.
- **Important symbols/config**:
  - `FFVulkanCodec` callback contract (`init_profile`, `init_pic_rc`, `init_pic_params`, header writers).
  - `FFVkEncodeCommonOptions` + `VULKAN_ENCODE_COMMON_OPTIONS` (`qp`, `quality`, `rc_mode`, `tune`, `usage`, `content`).
  - `FFVulkanEncodeDescriptor` binds codec ID to Vulkan codec extension/op and std header extension props.
- **Dependencies**:
  - FFmpeg codec internals + Vulkan video type system (`vulkan_video.h`), hw-base encoder types.
- **Integration role**:
  - Acts as the shared “plugin boundary” between generic core (`vulkan_encode.c`) and codec implementations.
- **Risks / caveats**:
  - `slots[32]` is fixed-size while runtime limits come from `caps.maxDpbSlots`; assumes caps never exceed this static array.
  - Many behaviors depend on codec callbacks being fully consistent with generic expectations.
- **Study notes**:
  - Read this first to map data ownership: generic `priv` vs codec `codec_priv`.
  - Option macro block is the user-facing control surface for all Vulkan encoders.

---

### `sources/multimedia/ffmpeg/libavcodec/vulkan_encode_av1.c`
- **Purpose**: AV1-specific Vulkan encode implementation: profile/level selection, AV1 picture/ref semantics, OBU header generation, HDR metadata OBUs, and AV1 session-parameter management.
- **Important symbols/config**:
  - `ff_vk_enc_av1_desc`, `enc_cb` (callback table), `ff_av1_vulkan_encoder`.
  - `VulkanEncodeAV1Context/Picture` with AV1 std structs (`StdVideoEncodeAV1*`, `VkVideoEncodeAV1*`).
  - `unit_elems` flags for metadata OBUs; `write_extra_headers()` handles hidden/tail OBUs for reordered output cases.
- **Dependencies**:
  - AV1 CBS stack (`cbs_av1`), AV1 level helpers, mastering/content-light side-data APIs.
  - Generic Vulkan encode core via `ff_vulkan_encode_init()` + common callbacks.
- **Integration role**:
  - Supplies AV1-specific `pNext` chains and std header structs into generic `VkVideoEncodeInfoKHR`.
  - Registers `av1_vulkan` FFmpeg encoder with shared receive path.
- **Risks / caveats**:
  - Contains explicit `TODO` (`pTileInfo`) and hardcoded assumptions (single temporal layer in RC path).
  - Reference-name assignment logic is complex; mistakes can break decoder reference mapping.
  - Session feedback override flow appears forced (`hasOverrides` manually set), so driver-override handling deserves scrutiny.
- **Study notes**:
  - Focus on `init_pic_params()` for frame-type/ref semantics and `write_extra_headers()` for non-independent frames.
  - Compare generated OBU flow with driver feedback roundtrip (`init_base_units()`).

---

### `sources/multimedia/ffmpeg/libavcodec/vulkan_encode_h264.c`
- **Purpose**: H.264 Vulkan encoder frontend with SPS/PPS+SEI/AUD construction, H.264 ref list management, slice header setup, and codec-specific RC/profile handling.
- **Important symbols/config**:
  - `ff_vk_enc_h264_desc`, `enc_cb`, `ff_h264_vulkan_encoder`.
  - `unit_elems` controls AUD, timing SEI, identifier SEI, recovery SEI, A/53 CC.
  - `vk_enc_h264_update_pic_info()`, `setup_refs()`, `setup_slices()` build per-picture std H.264 structures.
- **Dependencies**:
  - H.264 CBS (`cbs_h264`), H.264 level/data helpers, A/53 SEI utility, base H.264 unit generator (`hw_base_encode_h264`).
- **Integration role**:
  - Converts FFmpeg GOP/ref model into Vulkan H.264 std structs and NAL preamble data.
  - Hooks generic engine for command submission/output while owning all H.264 syntax metadata.
- **Risks / caveats**:
  - Multiple code comments say “really not sure” around mapping `pReferenceSlots` -> `RefPicList*`; high correctness risk.
  - Forced feedback override flags in `init_base_units()` may mask true driver behavior.
  - SEI payload assembly depends on runtime side data and can fail per-frame.
- **Study notes**:
  - Trace `init_base_units()` (SPS/PPS synthesis -> driver feedback -> possible override -> recreate params).
  - Validate ref-list modification (`mods/mmco`) against expected DPB transitions when debugging drift/artifacts.

---

### `sources/multimedia/ffmpeg/libavcodec/vulkan_encode_h265.c`
- **Purpose**: H.265/HEVC Vulkan encoder frontend handling VPS/SPS/PPS construction, RPS/list setup, slice segment metadata, HDR/A53 SEI injection, and profile/RC negotiation.
- **Important symbols/config**:
  - `ff_vk_enc_h265_desc`, `enc_cb`, `ff_hevc_vulkan_encoder`.
  - `VulkanEncodeH265Context/Picture` and `setup_refs()` for short-term RPS synthesis and list population.
  - `unit_elems` controls AUD + HDR CLLE/MDCV + A/53 CC.
- **Dependencies**:
  - H.265 CBS (`cbs_h265`), base HEVC unit generator (`hw_base_encode_h265`), mastering/content-light metadata APIs.
- **Integration role**:
  - Supplies HEVC std structs (`StdVideoEncodeH265*`) and extra NAL units while generic core handles Vulkan submission/readback.
- **Risks / caveats**:
  - Contains “really not sure” comments for reference slot/list mapping similar to H.264.
  - `if (base_ctx->gop_size & base_ctx->gop_size - 1 == 0)` has precedence ambiguity; likely not doing intended power-of-two test.
  - Feedback-override path is again forced; could hide driver capability/reporting mismatches.
- **Study notes**:
  - Inspect `init_sequence_headers()` + `base_unit_to_vk()` for SPS/PPS/VPS translation fidelity.
  - `setup_refs()` is the key for B/P correctness; verify RPS ordering and `used_by_curr_pic` flags when investigating decode incompatibilities.

