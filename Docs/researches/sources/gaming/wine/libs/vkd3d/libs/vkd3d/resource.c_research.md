# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d/resource.c

Source group: `group-020260-4d23406de1d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/vkd3d/libs/vkd3d/resource.c`

**Purpose**
- Core D3D12 resource layer for vkd3d: translates D3D12 heaps/resources/descriptors/query-heaps to Vulkan objects.
- Owns memory selection/allocation/binding, resource creation paths (committed/placed/reserved/external), CPU map/unmap behavior, descriptor/view creation, sampler creation, and null-resource bootstrapping.
- Implements COM-style interfaces and lifetime rules for `ID3D12Heap`, `ID3D12Resource(2)`, `ID3D12DescriptorHeap`, and `ID3D12QueryHeap`.

**Important symbols / configuration**
- Memory + heap:
- `is_cpu_accessible_heap()`, `vkd3d_select_memory_type()`, `vkd3d_allocate_device_memory()`, `vkd3d_allocate_buffer_memory()`, `vkd3d_allocate_image_memory()`.
- `d3d12_heap_init/create/destroy`, `validate_heap_desc()`, `d3d12_heap_get_memory_property_flags()`.
- Resource lifecycle + validation:
- `d3d12_resource_validate_desc()`, `d3d12_resource_validate_heap_properties()`, `d3d12_resource_init/create`.
- Creation entrypoints: `d3d12_committed_resource_create()`, `d3d12_placed_resource_create()`, `d3d12_reserved_resource_create()`, `vkd3d_create_image_resource()`.
- CPU access + copy helpers:
- `Map/Unmap`, `ReadFromSubresource/WriteToSubresource`, `d3d12_resource_invalidate()/flush()`.
- Tiled/sparse support:
- `d3d12_resource_init_tiles()`, `d3d12_resource_get_tiling()`, sparse checks in image creation.
- Descriptor/view system:
- Descriptor object cache (`vkd3d_desc_object_cache_get/push`), `vkd3d_view_create/destroy/decref`.
- Descriptor heap sync path: `d3d12_desc_mark_as_modified()`, `d3d12_desc_flush_vk_heap_updates_locked()`.
- View creation: `d3d12_desc_create_cbv/srv/uav/sampler`, `vkd3d_create_texture_view()`, `vkd3d_create_buffer_view()`.
- Null descriptors/resources:
- `VKD3D_NULL_BUFFER_SIZE`, `VKD3D_NULL_VIEW_FORMAT`, `vkd3d_init_null_resources()` + data upload/transition helper.
- Query heaps:
- `d3d12_query_heap_create()` maps D3D12 query heap types to Vulkan query pool types.

**Dependencies**
- Internal: `vkd3d_private.h`, format helpers (`vkd3d_format_*`), GPU VA allocator, queue abstraction, private store, mutex/atomic utilities, logging macros, HRESULT/VkResult conversion.
- Vulkan feature gates heavily used:
- `KHR_dedicated_allocation`, `EXT_mutable_descriptor_type`, `EXT_robustness2`, `EXT_texel_buffer_alignment`, `EXT_sampler_filter_minmax`, `KHR_sampler_mirror_clamp_to_edge`, sparse residency flags, transform feedback/queries support.
- D3D12/DXGI contracts are enforced/translated (heap types, resource desc/state constraints, view dimensions, sampler/filter semantics).

**Integration role**
- Sits on the hot path between higher-level D3D12 API objects and low-level Vulkan execution.
- Feeds descriptor heaps used by command recording/binding.
- Supplies null descriptors/resources to emulate D3D12 null binding behavior.
- Provides resource metadata (tiling/allocation info) needed by placement/residency and command logic elsewhere.

**Risks / limitations visible in code**
- Multiple `FIXME`/`WARN` paths indicate partial coverage (e.g., texture map behavior, some view dimensions/flags, protected sessions, some LOD clamp/depth slice cases).
- Fallback in `vkd3d_bind_heap_memory()` may allocate dedicated memory when placed binding constraints fail, potentially changing expected placement behavior/perf.
- CPU texture read/write path requires linear tiling and CPU-accessible heap; non-linear cases are explicitly not implemented.
- Sparse/tiled logic depends on device capabilities and assumes aspect/granularity mappings; unusual formats/devices may degrade to unsupported paths.
- Descriptor update path is lock/atomic heavy and performance-critical; race handling is intentionally best-effort (“harmless rewrite later”).

**Study notes**
- Read in this order for fastest understanding:
- 1) resource/heap creation + validation (`d3d12_resource_validate_desc`, `d3d12_resource_init`, `d3d12_heap_init`),
- 2) memory binding paths (committed vs placed vs reserved),
- 3) descriptor object model/caching + flush pipeline,
- 4) SRV/UAV/RTV/DSV creation mapping rules,
- 5) null resources and query heaps.
- Track `resource->flags` transitions (`EXTERNAL`, `DEDICATED_HEAP`, `LINEAR_TILING`, initial/present-state flags) to understand behavior branching.
- For debugging real issues, grep for emitted `FIXME/WARN` strings here; many reflect exact unsupported edge cases.

