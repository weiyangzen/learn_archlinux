# Research: sources/gaming/wine/dlls/wined3d/adapter_vk.c

Source group: `group-019726-6984d2118cb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wined3d/adapter_vk.c`

**Purpose**
- Vulkan backend adapter implementation for wined3d: loads Vulkan, creates instance/device/queues, initializes caps/feature levels, and provides adapter ops for resource/view/swapchain/query/sampler creation plus draw/dispatch and BO mapping/copy paths.

**Important symbols / configuration**
- `wined3d_adapter_vk_ops`: central vtable wiring Vulkan backend into core wined3d.
- Vulkan bootstrap: `wined3d_load_vulkan()`, `wined3d_init_vulkan()`, `enable_vulkan_instance_extensions()`, `wined3d_adapter_vk_init_device_extensions()`.
- Device creation: `adapter_vk_create_device()` with queue-family selection and feature-chain probing (`get_physical_device_info()` + `add_structure()`).
- Feature gating: `wined3d_disable_vulkan_features()` (explicitly turns off risky/unused features), `wined3d_adapter_vk_init_d3d_info()` (maps Vulkan caps/extensions to D3D-facing limits/flags).
- BO/memory path: `adapter_vk_map_bo_address()`, `adapter_vk_unmap_bo_address()`, `adapter_vk_copy_bo_address()`, allocator chunk ops.
- Sync helpers: `vk_access_mask_from_buffer_usage()`, `vk_pipeline_stage_mask_from_buffer_usage()`.

**Dependencies**
- Internal: `wined3d_private.h`, `wined3d_vk.h`, context/device/resource/view/query subsystems, command-stream (`wined3d_cs_*`), shader backends/pipes.
- External: Vulkan loader (`winevulkan.dll` / `vulkan-1.dll`), Win32 loader APIs (`LoadLibraryA`, `GetProcAddress`).

**Integration role**
- Acts as the Vulkan “platform layer” under generic wined3d abstractions.
- Bridges D3D-style resource/state operations to Vulkan command submission and synchronization.
- Supplies adapter/device-level capabilities used by higher layers (format info, feature level, shader limits, memory model).

**Risks / edge cases**
- Extension/API-version matrix is complex; wrong gating can cause startup failure or subtle runtime mismatches.
- BO map/unmap and DISCARD/NOOVERWRITE logic is synchronization-sensitive; mistakes can introduce stalls or stale data hazards.
- Some paths are intentionally permissive/stub-like (`adapter_vk_check_format()` returns `TRUE`), so correctness may rely on deeper validation elsewhere.
- Single physical-device selection (`count > 1` warning then picks first) limits multi-GPU correctness/selection behavior.

**Study notes**
- Trace the lifecycle in order: init Vulkan instance → select physical device/extensions → create logical device → initialize `d3d_info`/caps.
- Follow command-buffer ownership fields (`command_buffer_id`, `completed_command_buffer_id`) to understand hazard handling.
- Compare buffer barrier helpers with bind-mask-based barriers in `buffer.c` to see full sync model.

---

## `sources/gaming/wine/dlls/wined3d/buffer.c`

**Purpose**
- Cross-backend buffer resource core: location tracking (sysmem vs GPU BO), dirty-range management, map/unmap semantics, copy/update/COW behavior, plus GL and Vulkan backend-specific BO create/unload hooks.

**Important symbols / configuration**
- Buffer flags: `WINED3D_BUFFER_HASDESC`, `WINED3D_BUFFER_USE_BO`; streaming constant `SB_MIN_SIZE`.
- Location/dirty tracking: `wined3d_buffer_validate_location()`, `wined3d_buffer_invalidate_range()`, `buffer_invalidate_bo_range()`, `buffer_is_fully_dirty()`.
- Data migration: `wined3d_buffer_load_location()` (SYSMEM↔BUFFER), `wined3d_buffer_get_memory()`.
- Map/unmap core: `buffer_resource_sub_resource_map()` / `_unmap()` implements DISCARD/NOOVERWRITE, pin-sysmem behavior, and BO mapping.
- COW/share handling: `wined3d_buffer_acquire_bo_for_write()`, `wined3d_buffer_set_bo()`.
- Backend hooks:
  - GL: `wined3d_buffer_gl_*`, `wined3d_buffer_gl_binding_from_bind_flags()`.
  - Vulkan: `vk_buffer_usage_from_bind_flags()`, `vk_memory_type_from_access_flags()`, `wined3d_buffer_vk_*`, `wined3d_buffer_vk_barrier()`.

**Dependencies**
- Core resource/context APIs, command stream, upload paths (`upload_bo`), backend context/device BO alloc/free and copy/map helpers.
- GL/Vulkan headers and backend-specific support checks.

**Integration role**
- Central abstraction ensuring D3D map/copy behavior survives across radically different backends.
- Feeds vertex/index/compute consumers with current memory location while minimizing copies via dirty ranges and partial updates.
- Provides streaming buffer utility used by dynamic uploads.

**Risks / edge cases**
- Map path is policy-dense; regressions around DISCARD/NOOVERWRITE or `map_count` nesting can break app-visible semantics.
- Dirty-range growth/fallback-to-full-dirty impacts performance and correctness if range bookkeeping fails.
- BO sharing/COW relies on refcount and user invalidation; errors can cause use-after-free or stale bindings.
- Alignment fallback logic may disable BO path for some drivers, altering perf characteristics significantly.

**Study notes**
- Focus on `buffer_resource_sub_resource_map()` decision tree first; it explains most behavior.
- Then inspect how `wined3d_context_copy_bo_address()` is used to unify CPU/GPU copies across backends.
- Compare GL and Vulkan `prepare_location/unload_location` implementations to understand backend contracts.

---

## `sources/gaming/wine/dlls/wined3d/context.c`

**Purpose**
- Base context/state management helpers shared across backends: dirty-state invalidation, context initialization, and vertex stream/declaration translation into runtime stream info.

**Important symbols / configuration**
- State invalidation: `context_invalidate_state()`, `context_invalidate_compute_state()`.
- Context bootstrap: `wined3d_context_init()`, `wined3d_context_no3d_init()`.
- Resource lifetime hook: `context_resource_released()` clears current RT references.
- Declaration translation: `wined3d_stream_info_from_declaration()`, `fixed_get_input()`.
- Runtime stream materialization: `context_update_stream_info()` loads buffers (BO or sysmem) and sets `all_vbo`.

**Dependencies**
- Device state table (`state_table`), vertex declarations/shaders, buffer subsystem (`wined3d_buffer_load/get_memory/load_sysmem`), and debug helpers.
- Backend-specific behavior is invoked indirectly through buffer/context interfaces.

**Integration role**
- Converts D3D vertex declaration + stream state into backend-consumable stream descriptors.
- Drives “which states need re-emit” logic by marking representative dirty bits.
- Coordinates buffer sourcing rules (e.g., negative base-vertex forcing sysmem path) before draw submission.

**Risks / edge cases**
- Bitfield indexing for dirty states depends on representative mapping correctness.
- Negative `load_base_vertex_index` fallback avoids GL offset limits but can cause perf loss and tricky pointer math.
- Declaration-to-input mapping (`output_slot`, semantic lookup) can fail silently into missing attributes if shader/declaration mismatch exists.

**Study notes**
- Read `wined3d_stream_info_from_declaration()` and `context_update_stream_info()` together; they form the vertex-input pipeline handoff.
- Track when `STATE_INDEXBUFFER` gets invalidated on `all_vbo` transitions; this is important for backend rebinding behavior.
- This file is foundational glue; backend-specific draw code assumes these structures are already consistent.

