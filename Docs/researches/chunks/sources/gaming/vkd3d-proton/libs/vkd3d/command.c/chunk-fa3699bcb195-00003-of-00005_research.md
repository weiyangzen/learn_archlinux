## `sources/gaming/vkd3d-proton/libs/vkd3d/command.c` (chunk `524288-786432`)

### Purpose (chunk scope)
This chunk is a core part of vkd3d-proton’s D3D12 command-list translation layer. It handles high-frequency command recording paths: PSO/state binding, barriers/layout transitions, descriptor/root state, clears/UAV clears, indirect execution (including Vulkan DGC), query resolve/predication, and sampler feedback transcode paths.

### Important symbols and configuration
- `d3d12_command_list_SetPipelineState`: binds PSO, re-applies dynamic state defaults when needed, updates debug labels, breadcrumbs, profiling hooks, and pipeline-type switching/root invalidation behavior.
- `vk_image_layout_from_d3d12_resource_state`, `vk_image_layout_from_d3d12_barrier`: D3D12 state/layout to Vulkan layout mapping, with special handling for depth/stencil and sampler feedback resources.
- Barrier batch machinery:
  - `d3d12_command_list_barrier_batch_*`
  - `d3d12_command_list_barrier_batch_add_layout_transition`
  - overlap/duplicate detection via `vk_image_barrier_overlaps_subresource`.
- `d3d12_command_list_ResourceBarrier`: central transition/UAV/aliasing barrier translation and batching logic.
- Descriptor/root binding paths:
  - `SetDescriptorHeaps` split into heap/buffer/set backends.
  - Root signature setters and root table/root constants/root descriptor update paths.
  - Corrupt GPU handle guard (`MSB set` check) for app robustness.
- Attachment/clear paths:
  - `OMSetRenderTargets`, `ClearDepthStencilView`, `ClearRenderTargetView`.
  - Deferred clear queue (`d3d12_command_list_defer_attachment_clear`) and inline clear decisions.
- UAV clear stack:
  - `d3d12_command_list_clear_uav` (compute clear),
  - `d3d12_command_list_clear_uav_with_copy` (scratch-buffer fallback),
  - format fixups/masking helpers (`vkd3d_fixup_clear_uav_*`, `vkd3d_mask_uint_clear_color`).
- Query/predication:
  - query resolve LUT/hash (`vkd3d_query_lookup_*`),
  - `BeginQuery` / `EndQuery` / `ResolveQueryData`,
  - predication resolve to 32-bit scratch value (`SetPredication`).
- ExecuteIndirect:
  - classic path and DGC/state-template path (`d3d12_command_list_execute_indirect_state_template_dgc`),
  - batching via `d3d12_command_list_flush_dgc_batch`,
  - preprocess/execute mode split (`enum vkd3d_dgc_mode`).
- PIX debug decoding:
  - `decode_pix_blob`, `decode_pix_string`, `SetMarker/BeginEvent/EndEvent`.

Compile/config feature gates visible in this chunk:
- `VKD3D_ENABLE_BREADCRUMBS`
- `VKD3D_ENABLE_RENDERDOC`
- `VKD3D_ENABLE_PROFILING`
- `VKD3D_ENABLE_DESCRIPTOR_QA`
- runtime flags like `DEBUG_UTILS`, `RETAIN_PSOS`, `BREADCRUMBS`, `NO_CLEAR_UAV_SYNC`.

### Dependencies and integration role
- Heavy Vulkan dependency: sync2 (`vkCmdPipelineBarrier2`), dynamic rendering, debug utils, mesh/task, conditional rendering, transform feedback, DGC (`vkCmdExecuteGeneratedCommandsEXT`), query APIs.
- Relies on vkd3d internals: allocator scratch pools, VA map lookup, format/view helpers, meta-op compute pipelines, render-pass lifecycle and state invalidation systems.
- Integration-wise, this chunk is the “semantic bridge” that preserves D3D12 behavior while mapping it to Vulkan synchronization/layout/state rules.

### Risks and tricky areas
- Barrier correctness is fragile: overlapping subresource transitions, split-barrier mismatch (explicitly warned as unsupported in Vulkan), and implicit D3D12 ordering assumptions.
- Many robustness hacks for broken games (invalid descriptor VA, illegal format usage); correctness depends on defensive fallbacks.
- Frequent state invalidation/flush points can hurt performance if triggered often (render-pass breaks, pipeline rebinds, clear fallbacks, DGC patch paths).
- UAV clear/format reinterpretation logic is complex and format-sensitive; easy area for subtle data mismatch bugs.
- Query/predication and DGC paths combine compute + indirect + graphics synchronization, increasing hazard risk.
- Chunk ends mid-function (`d3d12_command_list_decode_sampler_feedback`), so full decode flow and cleanup path are only partially visible here.

### Study notes
- Read this together with earlier/later `command.c` chunks to complete render-pass lifecycle and state update call graph.
- For debugging regressions, trace these anchors first: `SetPipelineState`, `ResourceBarrier`, `SetDescriptorHeaps`, `ExecuteIndirect`, UAV clear entry points.
- For sync bugs, follow `transfer_batch`, `clear_uav_pending`, DSV decay handling, and barrier batch split conditions.
