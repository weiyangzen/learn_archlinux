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
