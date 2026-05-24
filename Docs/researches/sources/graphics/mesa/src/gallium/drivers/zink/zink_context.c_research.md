# Research: sources/graphics/mesa/src/gallium/drivers/zink/zink_context.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/drivers/zink/zink_context.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/zink/zink_context.c/chunk-de3c542aad75-00001-of-00002_research.md` |
| 2 | 262144-268572 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/zink/zink_context.c/chunk-de3c542aad75-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-de3c542aad75-00001-of-00002`

## `zink_context.c` (chunk `00001/00002`, bytes `0-262144`)

### Purpose
Core Gallium `pipe_context` implementation for Zink’s Vulkan backend. This chunk wires most state-setting entrypoints, descriptor/binding state tracking, renderpass lifecycle (dynamic rendering), synchronization/barrier behavior, batch flushing, resource rebinding, and context create/destroy paths.

### Important symbols and configuration
- Context lifecycle:
  - `zink_context_create`, `zink_context_destroy`
  - Initializes function table (`pipe_context` callbacks), descriptor mode paths, threaded-context integration, bindless tables, dynamic rendering state.
- Descriptor update paths:
  - `update_descriptor_state_ubo_*`, `update_descriptor_state_ssbo_*`, `update_descriptor_state_sampler`, `update_descriptor_state_image`
  - Dual paths for `ZINK_DESCRIPTOR_MODE_DB` vs lazy/traditional descriptor updates.
- Binding/unbinding and counters:
  - `update_*_bind_count`, `unbind_*`, `bind_*` helpers
  - Maintains per-resource bind counts/masks (`sampler`, `image`, `ubo`, `ssbo`, `fb`, `bindless`) and drives barrier/layout decisions.
- Sampler/view creation:
  - `zink_create_sampler_state`, `zink_create_sampler_view`, `get_buffer_view`
  - Handles border color extensions, format swizzles, depth/stencil swizzle workarounds, non-seamless cube emulation.
- Renderpass/dynamic rendering:
  - `begin_rendering`, `zink_batch_rp`, `zink_batch_no_rp(_safe)`, `zink_update_rendering_info`
  - Tracks `rp_changed`, load/store ops, clears, feedback loop state, transient/MSRTSS attachments.
- Sync/flush:
  - `zink_flush`, `flush_batch`, `zink_flush_memory_barrier`, `zink_texture_barrier`, `zink_wait_on_batch`
  - Handles deferred/asynchronous fences, export semaphore for `PIPE_FLUSH_FENCE_FD`, queue submission boundaries.
- Resource copies/transfers:
  - `zink_copy_buffer`, `zink_copy_image_buffer`, `zink_resource_copy_region`
  - Chooses command buffer (main/reordered/unsync), applies transfer barriers and swapchain readback rules.
- Rebind logic after storage/object changes:
  - `zink_resource_rebind`, `zink_rebind_all_buffers`, `zink_rebind_all_images`, `zink_context_replace_buffer_storage`

### Dependencies and interactions
- Internal Zink modules:
  - Descriptors (`zink_descriptors.h`), programs (`zink_program.h`), resource/surface (`zink_resource.h`, `zink_surface.h`), renderpass (`zink_render_pass.h`), clears/query/fence/kopper.
- Gallium/util stack:
  - `pipe_context` API, threaded context, upload manager, blitter, util format helpers, queues/fences, hash/set/dynarray/slab allocators.
- Vulkan API usage:
  - Sampler/image view/buffer view creation, dynamic rendering commands, pipeline barriers, queue idle/wait, semaphores, descriptor-get extension APIs.
- Threaded context hooks:
  - `parse_renderpass_info`, DSA/FS parse callbacks, `zink_tc_context_unwrap`, resource-busy callback.

### Integration role
This file is the execution nexus between Gallium front-end state changes and Vulkan command stream emission. It converts high-level binding/state ops into:
- descriptor payload mutations,
- resource usage + hazard metadata,
- renderpass begin/end transitions,
- batch submission and synchronization behavior.

### Risks and sharp edges
- High state complexity: many interdependent flags/counters (`rp_changed`, layout flags, `unordered_*`, bind masks); regressions can be subtle.
- Layout/barrier correctness depends on driver workaround flags (`general_layout`, depth/general layout, feedback-loop capabilities).
- Descriptor mode split (`DB` vs non-DB) doubles behavior paths and testing surface.
- Partial rebind and `rebind_count` logic for views/images is error-prone under threaded updates.
- Swapchain paths (`kopper` acquire/readback/present) are intertwined with flush/clear/rp transitions.
- Chunk ends mid-function (`add_implicit_feedback_loop`), so full feedback-loop resolution logic is incomplete in this view.

### Study notes
- Trace one flow end-to-end: `set_*` call → descriptor update → `zink_batch_rp` → `begin_rendering` → draw/flush.
- Build a map of per-resource counters/masks and when they increment/decrement.
- Compare `general_layout=true` vs false behavior; many branches collapse or diverge here.
- Treat `zink_descriptor_mode` as a primary axis when reasoning about bugs.
- Review chunk 2 for completion of feedback-loop logic and any teardown/submission details not fully visible here.

### Chunk 2: `chunk-de3c542aad75-00002-of-00002`

## CHUNK Notes: `zink_context.c` (`chunk-de3c542aad75-00002-of-00002`)

### Purpose
This chunk handles three runtime concerns in Zink’s context layer:
1. Detecting and enabling **implicit attachment feedback loops** for render targets sampled by active graphics shaders.
2. Applying **resource barriers/layout transitions** for compute or graphics usage.
3. Emitting optional **GPU debug markers** (Perfetto-visible labels) around command buffer regions.

### Important Symbols / Configuration
- `add_implicit_feedback_loop(ctx, res)` (function body shown partially):
  - Scans current framebuffer attachments (`ctx->framebuffer_state`) and compares them against shader sampler usage (`ctx->gfx_stages[stage]->info.textures_used[0]` and `res->sampler_binds[stage]`).
  - Validates overlap by mip level and layer to avoid false positives.
  - Updates:
    - `ctx->gfx_pipeline_state.feedback_loop` or `feedback_loop_zs`
    - `ctx->gfx_pipeline_state.dirty`
    - `ctx->rp_layout_changed`
    - `ctx->feedback_loops`
  - Chooses layout for dynamic framebuffer attachments depending on extension support:
    - `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT`
    - fallback `VK_IMAGE_LAYOUT_GENERAL`
  - Calls `update_feedback_loop_dynamic_state(ctx)`.

- `zink_update_barriers(ctx, is_compute, index, indirect, indirect_draw_count)`:
  - Consumes `ctx->need_barriers[is_compute]` set and swaps to alternate update set (`ctx->update_barriers[...]`) for iteration safety.
  - For each `zink_resource`:
    - Buffer: `buffer_barrier(...)`
    - Image with general-layout workaround: `image_barrier(..., VK_IMAGE_LAYOUT_GENERAL, ...)`
    - Otherwise evaluate layout via `zink_descriptor_util_image_layout_eval(...)`, with feedback loop integration.
  - Resets per-resource unordered access flags (`unordered_write`, `unordered_read`) after barriering.
  - Requeues resources that still need repeated barriering when mixed/multiple image binds exist.

- `zink_cmd_debug_marker_begin/end(...)`:
  - Guarded by `zink_tracing`.
  - Uses `vasprintf` + `CmdBeginDebugUtilsLabelEXT` / `CmdEndDebugUtilsLabelEXT`.
  - Returns whether begin marker was emitted; `end` checks `emitted`.

### Dependencies
- Vulkan stage/layout/access enums and debug utils extension calls.
- Mesa utility macros/helpers:
  - `u_foreach_bit`, `BITFIELD_BIT`
  - `_mesa_set_*` set operations
- Zink screen capabilities/workarounds:
  - `have_KHR_unified_image_layouts`
  - `have_EXT_attachment_feedback_loop_layout`
  - `driver_workarounds.general_layout`
- Zink descriptor/layout helpers and resource/sync APIs.

### Integration Role
- Sits on the critical path between state tracking and command recording.
- Bridges Gallium/Mesa shader/resource tracking to Vulkan-compliant synchronization and layout policy.
- Ensures framebuffer/sampler hazards are reflected in pipeline/renderpass state and image layouts before draw/dispatch.
- Adds low-overhead instrumentation hooks for GPU timeline debugging.

### Risks / Edge Cases
- Feedback-loop detection depends on accurate stage/texture usage masks; stale or mismatched masks could miss hazards or over-trigger slow paths.
- Forced `GENERAL` layout fallback can reduce performance on drivers lacking feedback-loop layout support.
- Barrier requeue logic (`write_bind_count` + `bind_count > 1`) may cause repeated synchronization overhead if bind tracking is noisy.
- Debug marker naming uses heap allocation (`vasprintf`); failure is handled, but frequent marker use can add CPU overhead.

### Study Notes
- Verify where `res->gfx_barrier`, `res->sampler_binds[]`, and `barrier_access[]` are produced/updated to understand correctness guarantees.
- Cross-check `zink_descriptor_util_image_layout_eval(...)` and `update_res_sampler_layouts(...)` for layout consistency after feedback-loop transitions.
- Inspect renderpass/dynamic rendering code paths tied to `ctx->rp_layout_changed` and `feedback_loop(_zs)` flags for pipeline cache invalidation behavior.
