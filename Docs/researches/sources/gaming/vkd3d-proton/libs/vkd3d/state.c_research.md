# Research: sources/gaming/vkd3d-proton/libs/vkd3d/state.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/vkd3d-proton/libs/vkd3d/state.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/libs/vkd3d/state.c/chunk-5b0b372b2e6a-00001-of-00002_research.md` |
| 2 | 262144-372573 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/libs/vkd3d/state.c/chunk-5b0b372b2e6a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5b0b372b2e6a-00001-of-00002`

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

### Chunk 2: `chunk-5b0b372b2e6a-00002-of-00002`

## `sources/gaming/vkd3d-proton/libs/vkd3d/state.c` (chunk `262144-372573`, partial file)

### Purpose
This chunk covers two major responsibilities in `state.c`:
- Final stages of D3D12 graphics PSO setup/creation and fallback variant management on Vulkan.
- Bindless descriptor subsystem initialization (heap path vs legacy descriptor-set path), including mutable descriptor and descriptor-buffer fast paths.

### Important symbols and configuration
- Graphics PSO lifecycle:
  - `d3d12_pipeline_state_init_graphics_spirv()`
  - `d3d12_pipeline_state_init_static_pipeline()`
  - `d3d12_pipeline_state_finish_graphics()`
  - `d3d12_pipeline_state_create()`
- Pipeline variant and fallback cache:
  - `d3d12_pipeline_state_create_pipeline_variant()`
  - `d3d12_pipeline_state_link_pipeline_variant()`
  - `d3d12_pipeline_state_get_pipeline()`
  - `d3d12_pipeline_state_get_or_create_pipeline()`
  - `d3d12_pipeline_state_find_compiled_pipeline()` / `...put_pipeline_to_cache()`
- Root signature derivation:
  - `d3d12_pipeline_create_private_root_signature()` extracts root signatures from shader bytecode when PSO desc omits one, and enforces compatibility hash matching across stages.
- Dynamic/fallback triggers include:
  - Unknown DSV format with depth test, tessellation patch control point mismatch, rasterization sample mismatch, dynamic multiview mask.
- Heavily used runtime/config flags and Vulkan feature gates:
  - `D3D12_PIPELINE_STATE_FLAG_DYNAMIC_*`
  - `VKD3D_DYNAMIC_STATE_*`
  - `VKD3D_CONFIG_FLAG_*` (`GLOBAL_PIPELINE_CACHE`, `PIPELINE_LIBRARY_LOG`, `...NO_SERIALIZE_SPIRV`, etc.)
  - Extension checks like GPL, descriptor buffer, mutable descriptor, depth bias control, conservative raster, depth clip enable.

### Dependencies
- Vulkan pipeline APIs and extensions:
  - `vkCreateGraphicsPipelines`, pipeline cache, shader module creation/destruction, descriptor set layout APIs.
  - GPL (`VK_EXT_graphics_pipeline_library`/KHR pipeline library link usage), descriptor buffer, mutable descriptor type.
- Internal helpers and state:
  - SPIR-V late compile path (`vkd3d_late_compile_shader_stages`), cache compatibility hashing, disk cache lookup/store, queue timeline tracing/profiling hooks.
  - Root signature object model and private store/destruction notifier infra.
  - Thread safety via `rwlock` around fallback pipeline list and shader module/code access.
- Descriptor feature/property introspection:
  - Uses Vulkan 1.2 limits/features and descriptor buffer properties to choose bindless strategy and descriptor sizes.

### Integration role
- This code is the bridge between D3D12 PSO semantics and Vulkan pipeline realities:
  - Builds early static pipelines when possible for performance.
  - Defers or recompiles variants when runtime state (DSV format/topology/sample count/view mask) requires specialization.
  - Balances memory vs recompilation by dropping SPIR-V blobs/modules based on cache/loading mode.
- Bindless init logic decides core descriptor model for the whole device:
  - Preferred heap/embedded-mutable fast path when hardware permits.
  - Fallback legacy multi-set model with mutable/split raw/typed options and host-copy templates.

### Risks and edge cases
- Complex feature matrix can produce subtle behavior differences across vendors/drivers.
- Fallback pipeline compiles are intentionally “late” and can cause runtime stutter.
- Descriptor packing/embedded metadata paths rely on strict descriptor size/alignment assumptions; unsupported devices drop to slower paths.
- Concurrent fallback creation has lock-protected paths, but still relies on careful module lifetime handling.
- Root signature auto-extraction failure or cross-stage incompatibility hard-fails PSO creation (`E_INVALIDARG`).

### Study notes
- Trace `d3d12_pipeline_state_create()` end-to-end first; it is the orchestration hub.
- Then study `d3d12_pipeline_state_create_pipeline_variant()` with and without:
  - `library_flags` (GPL path),
  - `key != NULL` (fallback/specialized path),
  - `VK_PIPELINE_COMPILE_REQUIRED` (identifier miss + late compile path).
- For bindless understanding, follow this order:
  - `vkd3d_bindless_state_init()` -> `...init_heap()` or `...init_legacy()` -> `vkd3d_bindless_state_add_binding()`.
- Pay attention to how null descriptor payloads are prebuilt for embedded mutable layouts; this is key to robust descriptor reinterpretation behavior.
