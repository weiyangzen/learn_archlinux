# Research: sources/graphics/mesa/src/intel/vulkan/genX_cmd_video_enc.c

Source group: `group-021565-209861b4ff8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/vulkan/genX_cmd_video_enc.c`

### Purpose
Implements Intel ANV Vulkan video encode command recording for H.264 and H.265 on `genX`, including hardware packet emission (MFX/HCP/VDENC), per-slice header insertion, reference setup, and inline query writeback for encoded byte count.

### Important symbols / configuration
- Entry point: `genX(CmdEncodeVideoKHR)` dispatches by codec op:
  - `anv_h264_encode_video(...)`
  - `anv_h265_encode_video(...)` (`#if GFX_VER >= 12`)
- Query tail handling:
  - `handle_inline_query_end(...)`
  - register constants `MFC_BITSTREAM_BYTECOUNT_FRAME_REG`, `HCP_BITSTREAM_BYTECOUNT_FRAME_REG`
- H.264 tuning/helpers:
  - `anv_get_max_vmv_range`, `anv_post_deblock_enable`, `update_costs`, `map_44_lut_value`
  - large static LUTs: `vdenc_const_qp_lambda*`, `vdenc_mode_const`, skip/transform threshold arrays
- H.265 tuning/helpers:
  - `anv_h265_get_ref_poc`, `lcu_max_bits_size_allowed`, `scaling_list`
  - static tables under Gen12+: `hcp_transform_skip_coeffs_tbl`, `hcp_transform_skip_lambda_tbl`, `hevc_sad_qp_lambda_tbl`
- Heavy use of `GFX_VER`/`GFX_VERx10` feature gates controls packet fields and supported path behavior.

### Dependencies
- Internal ANV/Intel media infrastructure:
  - `anv_private.h`, image/view/address helpers, `anv_batch_emit`, memory objects (`vid_mem`), MOCS helpers.
- Generated command pack macros:
  - `genxml/gen_macros.h`, `genxml/genX_video_pack.h`
- MI builder path:
  - `genX_mi_builder.h` with `MI_BUILDER_CAN_WRITE_BATCH false`
- Vulkan video std/extension structs and helpers:
  - `VkVideoEncode*KHR`, `StdVideo*`, `vk_find_struct_const`, `vk_video_find_*`, `vk_video_encode_*_slice_header`.

### Integration role
- Sits at command-buffer recording layer and translates Vulkan video encode state into a full hardware command stream.
- Bridges:
  - Vulkan session params (SPS/PPS/VPS, slice headers, references)
  - ANV image/surface memory layout
  - Intel media pipeline state packets (MFX for AVC, HCP for HEVC, VDENC for both paths).
- Finalizes optional inline query availability + encoded byte count writeback via MI commands.

### Risks / sharp edges
- Multiple explicit `TODO` + `assert(0)` paths (scaling matrices/lists, weighted offsets in AVC path, some DS/RC/scaled-ref pieces) can hard-fail for valid bitstreams/features.
- H.264 path compares slice type against H.265 enum names in weighted-pred branches:
  - `STD_VIDEO_H265_SLICE_TYPE_P/B` in AVC code looks suspicious and likely a bug-prone typo.
- Assumptions about slice header contiguity:
  - `next_slice_header = slice_header + 1` may be unsafe if headers are not contiguous allocations.
- Several “magic numbers taken from media-driver” in `VDENC_CMD1/2`; difficult to audit or retune, high maintenance risk.
- Some duplicated/overwritten assignments (e.g., `TransformSkipEnable` set twice in H.265 pic state) reduce clarity and can hide intent.
- Many fields default to NULL MOCS/address placeholders; behavior depends on hardware tolerance and exact feature usage.

### Study notes
- Best reading order:
  1. `genX(CmdEncodeVideoKHR)` dispatch and query tail.
  2. H.264 command sequence (pipe mode -> surfaces/buffers -> image/slice state -> PAK insert -> walker/flush).
  3. H.265 sequence (HCP + VDENC init, ref lists/weights, slice state, walker/flush).
- Map each emitted packet to Intel PRM/media-driver equivalents to validate required ordering and field semantics.
- Prioritize auditing all `assert(0)` feature gates against Vulkan profile capabilities exposed by ANV.

