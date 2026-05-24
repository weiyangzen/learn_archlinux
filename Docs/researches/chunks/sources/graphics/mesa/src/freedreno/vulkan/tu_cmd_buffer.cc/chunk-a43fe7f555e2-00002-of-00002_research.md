## `sources/graphics/mesa/src/freedreno/vulkan/tu_cmd_buffer.cc` (chunk `a43fe7f555e2-00002-of-00002`)

### Purpose
This chunk implements the core Vulkan command-buffer emission path for Freedreno TU around:
- Render pass / dynamic rendering transitions (`CmdBeginRenderPass2`, `CmdBeginRendering`, subpass switch/end).
- Graphics draw state emission and draw commands (direct, multi-draw, indirect variants).
- Compute dispatch emission (direct/indirect, including unaligned A7xx path).
- Barrier/sync/event/predication/buffer-marker plumbing at CP packet level.

### Important symbols and configuration
- Chip-specialized templates: `template <chip CHIP>` with major forks for `A6XX` vs `A7XX+` (and some `A8XX` behavior).
- Renderpass/subpass control:
  - `tu_emit_subpass_custom_resolve`, `tu_emit_custom_resolve_end`, `tu_emit_subpass_begin`.
  - `tu_CmdBeginRenderPass2`, `tu_CmdNextSubpass2`, `tu_CmdEndRenderPass2`.
  - Dynamic rendering: `tu_CmdBeginRendering`, `tu_CmdEndRendering2EXT`, suspend/resume chain state (`SR_*`).
- State/dirty tracking:
  - `cmd->state.dirty` flags (`TU_CMD_DIRTY_*`), dynamic Vulkan state dirty bitset.
  - Renderpass cache flush bits (`flush_bits`, `pending_flush_bits`).
- Const/param emission:
  - Push/shared consts and inline UBO loaders (`tu_emit_consts`, `tu6/7_emit_inline_ubo`).
  - FS/VS driver params (`tu_emit_fs_params`, `tu6_emit_vs_params`, `vs_params_offset`, `fs_params_offset`).
- LRZ/depth/stencil behavior:
  - Simplified stencil analysis (`tu6_update_simplified_stencil_state`).
  - Z mode selection (`tu6_build_depth_plane_z_mode`) with many correctness fallbacks.
- Draw/dispatch entry points:
  - Graphics: `tu_CmdDraw*`, `tu_draw_initiator`, `tu6_draw_common`.
  - Compute: `tu_dispatch`, `tu_emit_compute_driver_params`, `tu_CmdDispatch*`.
- Sync/event utilities:
  - `tu_barrier`, `tu_CmdPipelineBarrier2`.
  - `tu_write_event`, conditional rendering begin/end, `tu_CmdWriteBufferMarker2AMD`.

### Dependencies
- Heavy dependence on TU CS emit helpers (`tu_cs_emit_pkt7`, `tu_cs_emit_regs`, draw-state IB helpers).
- Depends on Vulkan common state helpers (`vk_common_*`, dynamic state structs, `vk_find_struct_const`).
- Uses IR3 compiler metadata (`ir3_const_state`, shader variant flags like `has_kill`, `writes_pos`, subgroup size).
- Uses device property quirks (`has_rt_workaround`, `indirect_draw_wfm_quirk`, `ubwc_coherency_quirk`, LRZ capabilities).

### Integration role
- This is the execution “spine” between high-level Vulkan commands and low-level Adreno CP packets.
- It coordinates renderpass policy (GMEM/sysmem/custom resolve), shader constants/descriptors, LRZ policy, cache/barrier semantics, and packet submission ordering for both graphics and compute.
- It is also where multiple HW/firmware workarounds are centralized.

### Risks and fragile areas
- Synchronization correctness is highly branch-dependent (renderpass vs non-renderpass cache objects, stage/access sanitization, pending flush carry-over).
- Multiple HW quirks are encoded as conditional packet sequences; regressions are easy if refactoring:
  - indirect draw `WAIT_FOR_ME` behavior,
  - UBWC coherency workaround,
  - compute instrlen context workaround,
  - CP load alignment handling for indirect params.
- LRZ/z-mode logic is complex and tied to FS side effects, stencil ops, feedback loops, and queries; subtle ordering changes can cause hangs/corruption/perf drops.
- Dynamic rendering suspend/resume chain state handling is stateful and easy to desynchronize (LRZ invalidation, pre-chain save/restore).
- FDM/custom resolve coordinate-space transforms are nontrivial and likely sensitive to multiview/subsampled cases.

### Study notes
- Trace from `tu_CmdDraw*`/`tu_CmdDispatch*` into `tu6_draw_common`/`tu_dispatch` to understand the minimum state that must be valid before packet emission.
- Map each quirk flag in `physical_device->info->props` to the exact packet workaround here.
- Validate interactions between dynamic rendering remaps (`CmdSetRenderingAttachmentLocations/InputAttachmentIndices`) and cache flush rules.
- LRZ investigation should follow: stencil simplification -> `tu6_emit_lrz` call site -> `tu6_build_depth_plane_z_mode` decisions.
