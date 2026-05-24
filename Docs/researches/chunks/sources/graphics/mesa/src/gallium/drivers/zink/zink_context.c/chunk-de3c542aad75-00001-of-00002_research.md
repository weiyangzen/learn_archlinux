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
