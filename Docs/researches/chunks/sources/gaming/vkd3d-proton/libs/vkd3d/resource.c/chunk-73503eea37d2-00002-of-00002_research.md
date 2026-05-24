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
