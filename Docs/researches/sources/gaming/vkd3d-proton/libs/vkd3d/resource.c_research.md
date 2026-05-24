# Research: sources/gaming/vkd3d-proton/libs/vkd3d/resource.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/vkd3d-proton/libs/vkd3d/resource.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/libs/vkd3d/resource.c/chunk-73503eea37d2-00001-of-00002_research.md` |
| 2 | 262144-460375 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/libs/vkd3d/resource.c/chunk-73503eea37d2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-73503eea37d2-00001-of-00002`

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

### Chunk 2: `chunk-73503eea37d2-00002-of-00002`

## `sources/gaming/vkd3d-proton/libs/vkd3d/resource.c` (CHUNK `00002/00002`)

### Purpose
This chunk implements the bulk of descriptor/view translation and heap infrastructure from D3D12 to Vulkan in vkd3d-proton:
- SRV/UAV creation for buffers and textures across three paths: `*_heap`, `*_embedded`, and legacy `*` descriptor-set writes.
- Sampler translation/creation (including custom border colors and reduction modes).
- RTV/DSV descriptor creation.
- `ID3D12DescriptorHeap` and `ID3D12QueryHeap` COM object lifecycle + backing Vulkan resources.
- Memory-topology heuristics for upload/descriptor heap memory policies.
- Global fallback descriptor-buffer allocation.

### Important symbols and configuration
- Descriptor creation entry points:
  - `d3d12_desc_create_srv*`, `d3d12_desc_create_uav*`, `d3d12_desc_create_sampler*`
  - Route based on resource kind (buffer vs texture) and descriptor model.
- Core SRV/UAV workers:
  - Buffers: `vkd3d_create_buffer_srv*`, `vkd3d_create_buffer_uav*`
  - Textures: `vkd3d_setup_texture_srv/uav_view`, `vkd3d_create_texture_srv/uav*`
- Mutable/split descriptor behavior is driven by bindless flags:
  - `VKD3D_BINDLESS_MUTABLE_TYPE_RAW_SSBO`
  - `VKD3D_BINDLESS_MUTABLE_TYPE_SPLIT_RAW_TYPED`
  - `VKD3D_SSBO_OFFSET_BUFFER`, `VKD3D_TYPED_OFFSET_BUFFER`
  - packed offsets like `packed_raw_buffer_offset`, metadata offsets.
- Descriptor backend selection is runtime:
  - `d3d12_device_use_descriptor_heap()`
  - `d3d12_device_uses_descriptor_buffers()`
  - otherwise legacy `vkUpdateDescriptorSets`.
- Vulkan descriptor-buffer path uses:
  - `vkGetDescriptorEXT`, `vkWriteResourceDescriptorsEXT`, `vkWriteSamplerDescriptorsEXT`.
- Compatibility/workaround knobs:
  - NVIDIA pre-maintenance11 texture view remap (`2D -> 2D_ARRAY`, `1D -> 1D_ARRAY`).
  - Raw/structured fallback format logic (`R32_UINT` fallback).
  - Optional preallocation of SRV mip clamp variants (`PREALLOCATE_SRV_MIP_CLAMPS`).
- QA/instrumentation hooks:
  - `VKD3D_ENABLE_DESCRIPTOR_QA`, debug descriptor writes/cookies, padding descriptors.

### Dependencies
- Heavy dependency on Vulkan EXT features:
  - descriptor buffer, mutable descriptors, custom border color, sampler minmax, acceleration structures.
- Uses many internal helpers/types:
  - `vkd3d_view_map_create_view`, `vkd3d_get_metadata_buffer_view_for_resource_*`,
    `d3d12_desc_decode_*`, bindless set/binding resolvers, debug cookie registries.
- Relies on device capability structs (`device->device_info.*`) for nearly every branch.

### Integration role
This is a central translation layer between D3D12 descriptor semantics and Vulkan execution:
- Converts D3D12 descriptor/view descriptions into Vulkan descriptor payloads/views.
- Encodes side metadata needed for fallback view reconstruction and clear/UAV behavior.
- Owns descriptor heap object layout/memory and host mappings used by descriptor copy/update paths.
- Establishes memory policy defaults (upload heap HVV/ReBAR heuristics) that affect global allocation behavior.

### Risks / edge cases visible in this chunk
- Multiple `FIXME/WARN` paths indicate partial or fragile behavior:
  - unsupported default buffer SRV/UAV descriptors,
  - unhandled view dimensions/flags,
  - custom border color limit exhaustion fallback.
- Behavior-sensitive vendor workaround (`vkd3d_texture_view_desc_fixup`) could diverge across drivers.
- Raw/typed aliasing and sibling descriptor clearing are subtle; bugs here can cause incorrect shader reads.
- Counter/UAV alias “hackery” and packed metadata offsets are layout-fragile.
- Sampler/accounting counters use optimistic atomics with acknowledged theoretical false positives.
- Memory heuristics (HVV/ReBAR budgets) are policy-based and may regress perf/memory pressure on atypical systems.

### Study notes
- Good next focus for understanding correctness:
  - `d3d12_desc_decode_*` structures and encoded CPU VA layout.
  - `vkd3d_bindless_state_*` set layout definitions and `set_info_mask` usage.
  - Descriptor copy fast paths using `fast_pointer_bank` and null descriptor templates.
- For debugging descriptor issues, trace:
  - `d.types->set_info_mask`, `single_binding`, `payload` writes, and QA cookie writes together.
- For perf analysis, compare descriptor-heap vs descriptor-buffer vs legacy descriptor-set branches in these same functions.
