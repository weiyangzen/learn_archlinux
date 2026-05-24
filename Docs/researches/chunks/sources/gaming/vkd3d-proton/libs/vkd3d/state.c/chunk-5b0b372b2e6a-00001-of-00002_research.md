## `sources/gaming/vkd3d-proton/libs/vkd3d/state.c` (CHUNK `chunk-5b0b372b2e6a-00001-of-00002`)

### Purpose
This chunk is the core D3D12 state translation layer for vkd3d-proton, covering:
- `ID3D12RootSignature` object lifetime and Vulkan layout/materialization.
- `ID3D12PipelineState` object lifetime, shader compilation, cached-SPIR-V reuse, and Vulkan pipeline creation.
- Large portions of D3D12-to-Vulkan state mapping (rasterizer/depth-stencil/blend/topology/dynamic state/input layout).
- Graphics/compute pipeline validation and compatibility checks before Vulkan creation.

### Important Symbols And Configuration
- Root signature lifetime/API: `d3d12_root_signature_*` (COM `QueryInterface/AddRef/Release`, private data, device access).
- Root-signature planning: `struct d3d12_root_signature_info` and `d3d12_root_signature_info_from_desc()` compute binding counts, push descriptors, cost, hoisted CBVs, and table metadata.
- Root-signature init paths:
- `d3d12_root_signature_init_local()` for local RS (DXR shader record layout).
- `d3d12_root_signature_init_global()` for standard RS (pipeline layouts, push constants/UBO fallback, descriptor tables/samplers).
- Descriptor mapping internals:
- `d3d12_root_signature_init_root_descriptor_tables()`
- `d3d12_root_signature_init_root_descriptors()`
- `d3d12_root_signature_init_global_mappings()`
- Pipeline-state API/lifetime: `d3d12_pipeline_state_*` (COM, refcounts, cached blob serialization).
- Shader compile/setup:
- `vkd3d_compile_shader_stage()`
- `vkd3d_setup_shader_stage()`
- `d3d12_pipeline_state_init_shader_interface()`
- State conversion helpers: `vk_*_from_d3d12`, `*_from_d3d12`, `blend_attachment_from_d3d12`, topology conversion, dynamic-state flags.
- Stream PSO parsing: `vkd3d_pipeline_state_desc_from_d3d12_stream_desc()` with strict duplicate/size/type checks.
- Key config/feature switches:
- `VKD3D_CONFIG_FLAG_IS_SET(...)` toggles many behaviors (`FORCE_STATIC_CBV`, `EXTENDED_DEBUG_UTILS`, `PIPELINE_LIBRARY_LOG`, subgroup workarounds, etc.).
- Compile-time blocks like `VKD3D_ENABLE_DESCRIPTOR_QA`, `VKD3D_ENABLE_BREADCRUMBS`.
- Device capability gating via `device->device_info`/`vk_info`.

### Dependencies
- Vulkan object creation/destruction and EXT features (descriptor buffers/heaps, shader module identifiers, graphics pipeline libraries, dynamic rendering, multiview, line rasterization, transform feedback).
- Internal vkd3d subsystems:
- Shader compiler/parser (`vkd3d_shader_*`).
- Bindless/descriptor heap infrastructure.
- Sampler state management.
- Private data store + destruction notifier.
- RW lock utilities and timeline tracing.
- Strong coupling to `d3d12_device` feature probing and workaround policy.

### Integration Role
This file is a central integration point between:
- DX12 root signature/pipeline semantics.
- Shader compilation inputs/metadata.
- Vulkan pipeline layouts, descriptor mappings, and final pipeline objects.
It acts as both validator and lowering layer, deciding when to emulate, hoist, fall back, or reject.

### Risks / Fragile Areas
- High complexity in descriptor-table/root-descriptor lowering; easy to regress binding indices or visibility masks.
- Dual refcount model (`refcount` + `internal_refcount`) requires strict discipline to avoid leaks/UAF.
- Many driver- and feature-specific branches increase behavior variance across GPUs/drivers.
- Late shader compilation path (`vkd3d_late_compile_shader_stages`) uses write locking and deferred ownership transfer of DXBC blobs; concurrency and lifetime bugs are possible.
- Strict signature validation can reject edge-case content; permissiveness vs correctness tradeoffs are scattered.
- Push descriptor / push constant sizing and fallback behavior are sensitive to device limits and per-pipeline flags.

### Study Notes
- Read in this order for understanding:
1. Root signature info/counting (`d3d12_root_signature_info_*`).
2. Root signature init (`*_init_local`, `*_init_global`, descriptor table/root descriptor builders).
3. Pipeline desc ingestion (`*_from_d3d12_*`, stream parser).
4. Shader compile/setup (`vkd3d_compile_shader_stage`, `vkd3d_setup_shader_stage`).
5. Graphics pipeline init/validation (`d3d12_pipeline_state_init_graphics_create_info`, partial in this chunk).
- This chunk ends mid-function (`d3d12_pipeline_state_init_graphics_create_info`), so final pipeline assembly and some cleanup/edge handling likely continue in chunk 2.
