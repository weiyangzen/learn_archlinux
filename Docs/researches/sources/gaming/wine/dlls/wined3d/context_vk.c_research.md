# Research: sources/gaming/wine/dlls/wined3d/context_vk.c

Source group: `group-019728-242810f46660`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wined3d/context_vk.c`

- **Purpose**
- Implements the Vulkan-backed `wined3d` context runtime: state translation (D3D-style state to Vulkan), resource allocation/freeing, command buffer lifecycle, descriptor updates, render pass/pipeline caching, and draw/compute state application.
- Centralizes synchronization-sensitive cleanup via deferred “retired object” destruction tied to command buffer completion IDs.

- **Important symbols / configuration**
- `vk_*_from_wined3d(...)` helpers map core enums (`cmp`, `blend`, `topology`, `stencil`, shader stage, cull/fill) into Vulkan values.
- Memory path:
- `wined3d_context_vk_allocate_memory()` chooses slab allocator vs direct `vkAllocateMemory` based on `WINED3D_ALLOCATOR_CHUNK_SIZE / 2`.
- `wined3d_allocator_chunk_vk_map/unmap()` maintains shared mapping with `map_count` and adapter mapped-memory accounting.
- Small-buffer slab path:
- `wined3d_context_vk_create_slab_bo()` allocates subranges from 32-slice BO slabs keyed by `{memory_type, usage, size}` in `bo_slab_available` RB tree.
- Deferred destruction:
- `wined3d_context_vk_destroy_vk_*()` and friends enqueue objects into `retired.objects` unless safe to destroy immediately.
- `wined3d_context_vk_cleanup_resources()` advances fences, reclaims retired objects, and recycles aux command buffers / descriptor pools.
- Command submission policy:
- Periodic submit knobs: `WINED3D_PERIODIC_SUBMIT_WORK_COUNT` (512) and `WINED3D_PERIODIC_SUBMIT_MAX_BUFFERS` (3).
- Descriptor management:
- Descriptor pool is coarse pre-sized (`1024` per descriptor type, `maxSets=512`), reset/recycled on fragmentation/OOPM.
- Pipeline/renderpass caches:
- RB trees for render passes, pipeline layouts, and graphics pipelines keyed by full structural descriptors (`memcmp` / staged compares).
- Dynamic-state feature switches depend on `vk_info` flags:
- `dynamic_state2`, `dynamic_patch_vertex_count`, `dynamic_multisample_state`, `dynamic_blend_state`, `dynamic_rasterizer_state`, `WINED3D_VK_EXT_EXTENDED_DYNAMIC_STATE`, etc.

- **Dependencies**
- Internal: `wined3d_private.h`, `wined3d_vk.h`, shader backend hooks (`shader_apply_draw_state`, `shader_apply_compute_state`), resource/view/sampler/query helpers, RB tree/list/bitmap utilities.
- Vulkan API surface: buffer/image creation, command buffers/fences, render pass/framebuffer, descriptor sets/pools/layouts, dynamic state commands, query pool reset/events, transform feedback extension entry points.

- **Integration role**
- Sits on the hot path for every graphics draw and compute dispatch:
- `wined3d_context_vk_apply_draw_state()` loads resources, begins render pass, binds pipeline/descriptors/buffers, emits dynamic state.
- `wined3d_context_vk_apply_compute_state()` does equivalent compute setup.
- Works as the stateful bridge between higher-level `wined3d` D3D emulation state and low-level Vulkan command recording/submission.
- Owns context init/teardown (`wined3d_context_vk_init/cleanup`) and long-lived caches/pools per context.

- **Risks / edge cases**
- Several `FIXME`/fallback paths indicate incomplete behavior: unhandled enums, null UAV/UAV-counter bindings, stream-output append mode.
- If retired-object allocation fails, code logs leaks and drops safe deferred cleanup.
- Descriptor pool sizing is static; heavy workloads may thrash pool reset/recreate behavior.
- Pipeline keys rely on large structural compares and pointer-copied state blobs; subtle key drift bugs are possible if any field is not normalized.
- Sample-count mismatches across RT/DS only `FIXME`-logged, not fully resolved.
- Query reset synchronization has nuanced event-based fallback when host query reset extension is absent.

- **Study notes**
- Useful reading order:
- command buffer lifecycle (`get_command_buffer` -> `submit_command_buffer` -> `wait_command_buffer` -> `cleanup_resources`)
- render pass/framebuffer lifecycle (`begin_render_pass` / `end_current_render_pass` / render pass cache)
- descriptor flow (`update_descriptors` and per-binding write helpers)
- draw/compute state applicators (`apply_draw_state`, `apply_compute_state`)
- This file is a key reference for understanding Vulkan backend correctness constraints: deferred destruction, resource barriers, and dynamic-state capability branching.

