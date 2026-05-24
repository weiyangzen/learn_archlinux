# Research: sources/graphics/mesa/src/intel/vulkan/genX_cmd_video.c

Source group: `group-021564-09b685162766`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/vulkan/genX_cmd_video.c`

**Purpose**
- Implements Intel ANV Vulkan video command-buffer paths for `vkCmdBegin/Control/EndVideoCodingKHR` and `vkCmdDecodeVideoKHR`.
- Translates Vulkan video decode parameters into low-level GEN command streams (`HCP`, `MFX`, `AVP`, `VD_*`) for H.264, H.265/HEVC, AV1, and VP9.

**Important Symbols / Configuration**
- Entry points: `genX(CmdBeginVideoCodingKHR)`, `genX(CmdControlVideoCodingKHR)`, `genX(CmdEndVideoCodingKHR)`, `genX(CmdDecodeVideoKHR)`.
- Codec backends: `anv_h264_decode_video`, `anv_h265_decode_video`, `anv_av1_decode_video` (+ tile helpers), `anv_vp9_decode_video`.
- Heavy generation gating via `#if GFX_VER...` / `GFX_VERx10...` and workaround gate `INTEL_WA_1508208842_GFX_VER`.
- Uses `anv_batch_emit` + `GENX(...)` packet structs to program decode hardware state.
- Uses per-session scratch/state memory slots (`vid->vid_mem[ANV_VID_MEM_*]`) for rowstores, metadata, probability tables, CDF tables, MV buffers, etc.
- AV1-specific globals: rowstore cache offsets and super-res state (`luma_xstep_qn`, `chroma_xstep_qn`, `luma_x0_qn[]`, `chroma_x0_qn[]`).

**Dependencies**
- ANV internals: `anv_private.h`, batch/address helpers (`anv_mocs`, `anv_image_dpb_address`, `anv_image_dmv_top_address`, BO map/unmap, etc.).
- GEN XML packet definitions: `genxml/gen_macros.h`, `genxml/genX_video_pack.h`.
- Vulkan video helper layer: `vk_video_get_*_parameters`, `vk_video_parse_h265_slice_header`, scaling-list derivation, reference helpers.
- Z-scan tables from `util/vl_zscan_data.h` for matrix reordering.

**Integration Role**
- Sits at the ANV Vulkan-driver command recording layer: consumes `VkVideoDecodeInfoKHR` and pushes hardware packet sequences into the command buffer.
- Maintains cross-frame/session decode state (`vid->prev_refs` for AV1, `vp9_last_frame`/probability state for VP9, AV1 CDF initialization on begin).
- Handles optional inline query signaling (`handle_inline_query_end`) at decode end.

**Risks / Fragile Areas**
- Large amount of codec/gen-conditional state programming; easy to regress one platform path while fixing another.
- AV1 super-res helper state is file-static/global (`*_xstep_qn`, `*_x0_qn`), which is potentially unsafe under concurrent command recording across sessions.
- `anv_vp9_get_ref_idx` returns `uint8_t` but uses `return -1`; callers index reference arrays without explicit invalid check (assumes spec-valid references).
- Many hardcoded bitstream assumptions (e.g., H264/H265 `+3` header skip, 4KB alignment math); malformed or unusual streams are sensitive areas.
- Some explicit TODO/unfinished behavior exists (e.g., AV1 segmentation stream-in/out flags, partial handling comments, `anv_finishme` for pre-Xe2 film grain).

**Study Notes**
- Read in this order for comprehension:
  1. Top-level command entrypoints and codec dispatch.
  2. One codec path end-to-end (VP9 is shortest coherent state machine).
  3. H.265 slice parse + packet emission loop (reference handling + QM/tile state).
  4. AV1 tile path (`anv_av1_tiles_info` → `anv_av1_calculate_xstep_qn` → per-tile decode) and CDF/reference carry-over.
- Track three recurring patterns: surface state programming, pipe-buf address state wiring, and final pipeline flush/sync packets.


