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
