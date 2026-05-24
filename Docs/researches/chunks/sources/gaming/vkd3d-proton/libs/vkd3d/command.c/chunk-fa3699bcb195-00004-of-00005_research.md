## `sources/gaming/vkd3d-proton/libs/vkd3d/command.c` (Chunk `fa3699bcb195-00004-of-00005`)

### Purpose
This chunk covers the command-recording and submission “hot path” for advanced D3D12 features on Vulkan: resolve variants, render pass begin/end with attachment-resolve deduction, RTAS/OMM build + dispatch rays, enhanced barriers, command queue submission scheduling, fence/wait ordering, and sparse tile mapping updates.

### Important symbols and configuration
- `d3d12_command_list_ResolveSubresourceRegion()`:
  - Branches resolve modes (`AVERAGE/MIN/MAX`, `DECOMPRESS`, sampler-feedback encode/decode).
  - Uses explicit barrier batching and layout transitions for resolve/copy safety.
- Render-pass resolve pipeline:
  - `d3d12_command_list_deduce_attachment_resolve()`
  - `d3d12_command_list_add_render_pass_resolve()`
  - `d3d12_command_list_resolve_render_pass_attachments()`
  - Chooses on-tile attachment resolves when constraints/features permit; otherwise defers fallback resolves.
- Ray tracing / micromaps:
  - `d3d12_command_list_BuildRaytracingAccelerationStructure()`
  - `d3d12_command_list_build_raytracing_blas_and_tlas()`
  - `..._build_raytracing_opacity_micromap_array_{ext,khr}()`
  - Batched RTAS/OMM build arrays plus fixup phase (`d3d12_command_list_fixup_rtas_batch()`).
- Enhanced barriers mapping:
  - `vk_stage_flags_from_d3d12_barrier()`
  - `vk_access_flags_from_d3d12_barrier()`
  - `vk_sanitize_stage_flags_for_access()`
  - Converts D3D12 enhanced barrier sync/access/layout semantics to Vulkan sync2.
- Queue submission orchestration:
  - `d3d12_command_queue_ExecuteCommandLists()`
  - `d3d12_command_queue_execute()`
  - Handles command-buffer ordering, suspend/resume fixups, indirect-barrier hoisting, query-reset hazards, staggered submissions, fallback queue submits.
- Feature/behavior flags influencing paths:
  - Device features (`independentResolve`, fragment shading rate, ray tracing tier, OMM KHR/EXT mode).
  - Workarounds/config (`tiler_suspend_resume_relax_load_store_op`, `NO_STAGGERED_SUBMIT`, breadcrumb/debug flags).

### Dependencies
- Vulkan sync2 and dynamic rendering APIs (`vkCmdPipelineBarrier2`, `vkCmdBeginRendering`, `vkQueueSubmit2`, timeline semaphores).
- VK ray tracing + micromap extensions (`VK_KHR_acceleration_structure`, `VK_EXT_opacity_micromap` / KHR-style path).
- Internal subsystems:
  - VA map placement/lookup for AS/OMM handles.
  - Command allocator, barrier batcher, transfer batch, DGC batch, breadcrumb tracing, fence worker.
  - Resource/view metadata (`d3d12_resource`, `vkd3d_view_map`, format helpers).

### Integration role
- Central translation layer between high-level D3D12 command list semantics and low-level Vulkan command streams.
- Ensures correctness across tricky cross-feature interactions:
  - render pass suspend/resume compatibility,
  - aliasing/resource-init transitions,
  - queue/fence ordering under virtual queue multiplexing,
  - fallback behavior when feature constraints block fast paths.

### Risks and edge cases
- Very high synchronization complexity: subtle stage/access/layout mismatches can cause data hazards or GPU hangs.
- Resolve behavior depends on strict format/subresource/full-rect constraints; fallback/attachment-resolve divergence is easy to regress.
- RTAS/OMM batch fixups rely on pointer/index consistency after dynamic array growth.
- Submission reordering (indirect hoisting, staggered submit, fallback queue) increases ordering-risk surface.
- Sparse mapping paths are stateful and hazard-tracked; chunk ends mid-function (`...register_sparse_hazard`), so full hazard resolution logic is not visible here.

### Study notes
- Read this area as layered pipelines:
  1. API entrypoints validate + classify mode.
  2. State/batch builders accumulate work.
  3. Flush points enforce ordering (`end_render_pass`, `end_transfer_batch`, barriers).
  4. Queue submit logic reorders/splits while preserving semantic dependencies.
- For auditing, start from these invariants:
  - “No work requiring incompatible render-pass state can remain pending.”
  - “Every access mask has supporting stage flags after sanitization.”
  - “Fallback submission paths still serialize with main queue timeline.”
- This chunk is a partial view; especially sparse hazard handling and later queue code should be cross-checked in following chunk(s).
