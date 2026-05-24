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
