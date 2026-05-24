## `sources/gaming/vkd3d-proton/libs/vkd3d/resource.c` (chunk `00001/00002`)

### Purpose
This chunk is the core D3D12-resource-to-Vulkan translation layer for vkd3d-proton: it validates D3D12 resource descriptions, creates/binds Vulkan buffers/images, manages sparse resources, builds/caches views/samplers/descriptors, and implements much of `ID3D12Resource2`.

### Important symbols and configuration
- Resource identity/debug:
  - `vkd3d_allocate_cookie()`, `global_cookie_counter`, `global_cookie_va_timestamp`.
- Buffer/image creation:
  - `vkd3d_create_buffer[_explicit_usage]()`, `vkd3d_get_image_create_info()`, `vkd3d_create_image()`.
  - Heavily feature-gated with Vulkan maintenance/extension flags.
- Format/compatibility:
  - `vkd3d_get_format_compatibility_list()`, `vkd3d_get_castable_format_compatibility_list()`.
  - Mutable/extended usage flags and castable-format handling.
- Allocation/alignment:
  - `vkd3d_get_image_allocation_info()`, `d3d12_resource_supports_small_resource_alignment()`, alignment padding logic.
- Sparse/tiled resources:
  - `d3d12_resource_get_tiling()`, `d3d12_resource_init_sparse_info()`, `d3d12_resource_init_page_table()`.
- COM/lifecycle:
  - `d3d12_resource_AddRef/Release`, `d3d12_resource_destroy()`, weak-ref + deferred destroy paths.
- View/sampler caches:
  - `vkd3d_view_map_*`, `vkd3d_sampler_state_*`, hash-based dedup + locking.
- Descriptor plumbing:
  - `d3d12_desc_copy*`, `d3d12_desc_create_cbv*`, buffer/texture/RTAS view creation helpers.
- Notable config/workaround flags:
  - `DISABLE_*_COMPRESSION`, `DEFER_RESOURCE_DESTRUCTION`, `FORCE_INITIAL_TRANSITION`,
    `REJECT_PADDED_SMALL_RESOURCE_ALIGNMENT`, `PLACED_TEXTURE_ALIASING`, `DEBUG_UTILS`, `BREADCRUMBS`.

### Dependencies
- Internal modules: `vkd3d_private.h`, `vkd3d_d3dkmt.h`, `vkd3d_rw_spinlock.h`, `vkd3d_descriptor_debug.h`, `hashmap.h`.
- Vulkan API + many extensions (`maintenance5/8/9/11`, descriptor buffer, image compression control, micromap, RTAS, etc.).
- D3D12/DXGI type system and state/flag semantics.
- Threading primitives: atomics, rw spinlocks, `pthread_mutex`.

### Integration role
This file sits at the center of resource management:
- Upstream: receives API-level D3D12 resource/view/descriptor requests.
- Downstream: programs Vulkan objects, memory allocator, VA map, queue/timeline sync, descriptor heaps, debug tracing/QA.
- Cross-cutting: encodes driver-specific behavior and compatibility workarounds that affect correctness and performance globally.

### Risks and edge cases
- High complexity and many driver-specific heuristics; behavior can shift across driver versions.
- Multiple `FIXME`/fallback paths (`E_NOTIMPL`, fallback committed for sparse) indicate incomplete feature coverage.
- Alignment/padding logic for “small resources” is subtle and can reject or reinterpret app expectations.
- Sparse resource handling is synchronization-heavy; deferred destruction and retained refs intentionally trade memory for stability.
- Descriptor/view cache pressure is explicitly warned (possible OOM behavior on extreme typed-view churn).
- Chunk ends mid-function (`vkd3d_create_buffer_srv_heap`), so remaining descriptor logic is incomplete in this view.

### Study notes
- Good reading order:
  1. Validation path: `d3d12_resource_validate_*`.
  2. Creation path: `d3d12_resource_create*` + `vkd3d_get_image_create_info`.
  3. Sparse path: `d3d12_resource_init_sparse_info` + page-table init.
  4. View/sampler cache: `vkd3d_view_map_*`, `vkd3d_sampler_state_*`.
  5. Descriptor write/copy path.
- Watch for “policy knobs” via `VKD3D_CONFIG_FLAG_IS_SET(...)`; many correctness/perf decisions are runtime-configurable.
