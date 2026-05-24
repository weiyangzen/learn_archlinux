## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/dispatch_functions.h` (chunk view)

### Purpose
This chunk is the late/generated portion of Vulkan Validation Layers dispatch wrappers: `static inline Dispatch*` functions that forward Vulkan calls to function pointers stored in per-handle dispatch tables (`vvl::GetDispatchDevice(...)` / `vvl::GetDispatchInstance(...)`).

### Important symbols and configuration
- Core pattern:
  - `auto dispatch = vvl::GetDispatchDevice(handle)` or `vvl::GetDispatchInstance(handle)`
  - then direct call: `dispatch->FunctionName(...)`
- Extension-heavy wrappers in this chunk include families for:
  - `ARM` tensor/data-graph/shader-instrumentation APIs
  - `NV` optical flow, latency, cooperative vector/matrix, acceleration structure variants
  - `EXT` shader objects, generated commands, mesh tasks, decompression, indirect execution sets
  - `KHR` ray tracing + acceleration structure APIs
  - `QCOM`, `AMD`, and others
- Platform gates:
  - `#ifdef VK_USE_PLATFORM_SCREEN_QNX`
  - `#ifdef VK_USE_PLATFORM_OHOS`
  - `#ifdef VK_USE_PLATFORM_METAL_EXT`
  - `#ifdef VK_USE_PLATFORM_UBM_SEC`
- Version-compat helper wrappers at end:
  - `DispatchGetPhysicalDeviceFeatures2Helper`
  - `DispatchGetPhysicalDeviceProperties2Helper`
  - related `*2Helper` methods select Vulkan 1.1 core entrypoint vs `KHR` alias based on `APIVersion api_version`.

### Dependencies
- Vulkan handle/type universe (`VkDevice`, `VkCommandBuffer`, extension structs/enums).
- Validation-layer dispatch infrastructure (`vvl::GetDispatchDevice`, `vvl::GetDispatchInstance`, dispatch table members).
- Generated naming consistency between Vulkan XML/prototypes and dispatch-table fields.

### Integration role
- Acts as the thin ABI bridge used internally by validation code to invoke driver/layer-next calls without hardcoding function pointer lookup at call sites.
- Centralizes extension/core aliasing logic for “2” query APIs so callers can use one helper regardless of negotiated API version.

### Risks / maintenance concerns
- Generated file drift: mismatches between generated wrappers and dispatch-table struct members will break build or runtime routing.
- Handle-domain correctness is critical (device vs instance lookup); wrong lookup would call invalid table.
- API-version helper behavior must stay aligned with loader/runtime expectations for core-vs-KHR equivalents.
- Platform-guarded functions can silently disappear per build target; call sites must be similarly guarded.

### Study notes
- For understanding call flow, pair this file with:
  - dispatch table declarations/initialization (where `dispatch->X` pointers are loaded),
  - codegen inputs/templates (to see how new Vulkan extensions get added),
  - validation call sites that prefer `Dispatch*Helper` for compatibility-sensitive queries.
