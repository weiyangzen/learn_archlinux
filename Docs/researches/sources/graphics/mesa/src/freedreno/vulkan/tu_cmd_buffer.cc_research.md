# Research: sources/graphics/mesa/src/freedreno/vulkan/tu_cmd_buffer.cc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/freedreno/vulkan/tu_cmd_buffer.cc`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/vulkan/tu_cmd_buffer.cc/chunk-a43fe7f555e2-00001-of-00002_research.md` |
| 2 | 262144-393838 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/vulkan/tu_cmd_buffer.cc/chunk-a43fe7f555e2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a43fe7f555e2-00001-of-00002`

## `sources/graphics/mesa/src/freedreno/vulkan/tu_cmd_buffer.cc` (chunk `00001/00002`)

### Purpose
This chunk implements most of Turnip’s Vulkan command-buffer recording/execution core for Adreno A6xx/A7xx/A8xx, including:
- command buffer lifecycle (`create/reset/destroy/begin/end`)
- render-pass execution paths (GMEM tiling vs sysmem)
- hardware binning and concurrent binning control
- cache/flush/barrier translation from Vulkan sync2 to GPU events
- descriptor/draw-state binding and patchable command streams
- tracing and autotune hooks for render-mode and preemption decisions

### Important symbols and configuration
- Chip-specialized templates: many paths are `template <chip CHIP>` with `TU_GENX(...)` dispatch.
- Status tracking:
- `tu_cmd_buffer_setup_status_tracking`, `tu_cmd_buffer_status_check_idle`, `tu_cmd_buffer_status_gpu_write`
- Debug-gated by `TU_DEBUG_START(CHECK_CMD_BUFFER_STATUS)`.
- Cache/flush machinery:
- `tu6_emit_flushes`, `tu_emit_cache_flush`, `tu_emit_cache_flush_renderpass`, `tu_emit_cache_flush_ccu`
- `tu_flush_for_access`, `tu_flush_for_stage`, `vk2tu_access`, `vk2tu_src_stage`, `vk2tu_dst_stage`
- Render mode selection:
- `use_sysmem_rendering`, `use_hw_binning`, `tu_cmd_render`, `tu_cmd_render_tiles`, `tu_cmd_render_sysmem`
- Autotune integration via `cmd->device->autotune`.
- Binning / VSC / tiling:
- `tu6_lazy_init_vsc`, `update_vsc_pipe`, `emit_vsc_overflow_test`, `tu6_emit_binning_pass`, `tu6_emit_tile_select`
- FDM-related patching and tile transform support (`tu_enable_fdm_offset`, `fdm_bin_patchpoints` usage).
- Concurrent binning (A7xx+):
- `tu7_emit_concurrent_binning_*`, `tu7_set_thread_*_patchpoint`, on-chip timestamp/barrier helpers.
- Render-pass attachments:
- ZS/MRT setup (`tu6_emit_zs`, `tu6_emit_mrt`)
- input attachments (`tu_emit_input_attachments`, dual descriptors for depth/stencil handling)
- resolve/unresolve/store/load paths for GMEM and sysmem.
- Descriptor handling:
- `tu_bind_descriptor_sets`, `tu6_emit_descriptor_sets`, descriptor-buffer EXT entrypoints, push descriptors.
- Secondary command buffer chaining:
- `tu_CmdExecuteCommands` plus `tu_append_pre_chain`, `tu_append_post_chain`, `tu_append_pre_post_chain`, `tu_restore_suspended_pass`.

### Dependencies
- Internal Turnip/freedreno modules:
- command stream emitters (`tu_cs.*`), clears/blits, images/buffers, LRZ/VRS, tile config, autotune, tracepoints.
- Vulkan common helpers from Mesa (`vk_*`), dynamic state framework, render pass abstractions.
- GPU event metadata (`fd_gpu_events<CHIP>`) and many packet/register macros for CP/RB/GRAS/SP/VPC/etc.

### Integration role
This file is the central bridge between Vulkan API commands and low-level Adreno packet streams. It coordinates:
- dynamic state/pipeline/descriptors -> draw state packets
- render pass semantics -> GMEM/sysmem/binning execution strategy
- synchronization semantics -> concrete cache flush/invalidate/wait packet sequences
- secondary command buffer composition and suspended render-pass flow

### Risks and tricky areas
- High chip-divergence risk: many A6xx/A7xx/A8xx branches and hardware quirks.
- Concurrency/race sensitivity:
- BR/BV thread coordination, on-chip barriers/timestamps, concurrent binning patchpoints.
- State patching complexity:
- runtime command buffer patchpoints for FDM, visibility stream, CB control can regress correctness if stale or misordered.
- Synchronization correctness:
- subtle mapping from Vulkan stages/access to UCHE/CCU/CP operations; bugs can be silent data hazards.
- Render-mode transitions:
- frequent switching GMEM/sysmem/binning paths with per-subpass resolves/unresolves and conditional execution logic.

### Study notes
- Start by tracing end-to-end flow: `tu_BeginCommandBuffer` -> draw/dispatch recording -> `tu_EndCommandBuffer`.
- Then isolate render-pass paths:
- sysmem path: `tu6_sysmem_render_begin/end`
- gmem path: `tu6_tile_render_begin` -> per-tile loop -> `tu6_tile_render_end`
- Focus on synchronization model:
- `vk2tu_access` + `tu_flush_for_access` + `tu_flush_for_stage`.
- For A7xx+, separately map concurrent binning protocol and its predicate/patchpoint control.
- This chunk ends mid-function (`tu7_emit_subpass_shading_rate`), so shading-rate completion details are in chunk 2.

### Chunk 2: `chunk-a43fe7f555e2-00002-of-00002`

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
