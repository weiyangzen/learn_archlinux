### `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (chunk `7c648919a0bf-00005-of-00013`)

**Purpose**
- This chunk is a large mid-file block of Wine Vulkan ABI translation helpers.
- It converts Vulkan structs between Windows-side layouts (`*32`, and some win64 variants) and host-native Vulkan structs, especially for create-info structs with `pNext` chains.
- It also includes selected reverse conversions (`host_to_win32`) for output/feedback data.

**Important symbols and patterns**
- Core alloc/copy flow:
  - `conversion_context_alloc(ctx, sizeof(...))`
  - `UlongToPtr(...)` / `PtrToUlong(...)` for 32-bit pointer marshalling
  - `memcpy(...)` for fixed arrays/byte payloads
- Repeated conversion pattern:
  - Initialize base fields (`sType`, `pNext = NULL`, scalar members)
  - Walk `pNext` chain via `VkBaseInStructure32`/`VkBaseInStructure`
  - `switch (in_header->sType)` and append converted extension structs
- Prominent converters in this chunk:
  - Pipeline-related: `convert_VkGraphicsPipelineCreateInfo_win32_to_host`, `convert_VkRayTracingPipelineCreateInfoKHR/NV_win32_to_host`, plus matching partial `*_host_to_win32` for creation feedback.
  - Render pass and subpass trees: `convert_VkRenderPassCreateInfo*`, `convert_VkSubpassDescription*`, `convert_VkAttachment*`.
  - Resource creation: `convert_VkImageCreateInfo*`, `convert_VkImageViewCreateInfo*`, `convert_VkSwapchainCreateInfoKHR_win32_to_unwrapped_host`.
  - Sync/object creation: `convert_VkFenceCreateInfo*`, `convert_VkSemaphoreCreateInfo*`.
  - Video and codec parameter translation: AV1/H264 session/profile/session-parameters structs and nested std headers.
  - Performance counter structs and shader instrumentation descriptors.
- Error/coverage markers:
  - `FIXME("Unhandled sType %u.\n", ...)`
  - `FIXME("Unexpected pNext\n")`

**Dependencies**
- Vulkan type universe: many core + extension structs (`KHR`, `EXT`, `NV`, `QCOM`, `ARM`, `VALVE`, etc.).
- Wine Vulkan handle helpers:
  - `wine_vk_unwrap_handle(...)`
  - `vulkan_swapchain_from_handle(...)`
  - `vulkan_device_memory_from_handle(...)`
- Windows interop types/functions:
  - `SECURITY_ATTRIBUTES32`, `HINSTANCE`, `HWND`, wide strings, callback pointer casts.
- Internal helper converters for nested arrays/structs (many called from this chunk, defined elsewhere in file).

**Integration role**
- Acts as the marshaling boundary between Windows app ABI and host Vulkan driver ABI inside Wine’s thunk layer.
- Ensures `vkCreate*`/query calls can pass complex nested structs and extension chains correctly across architecture/ABI boundaries.
- Reverse conversion paths propagate selected host-returned data back into Win32 memory layouts.

**Risks / correctness hotspots**
- **Extension coverage drift:** unhandled `sType` values degrade feature support; manifests as `FIXME` and missing behavior.
- **Shallow vs deep pointer handling:** many fields are pointer-reinterpreted (`UlongToPtr`) rather than deep-copied; correctness depends on call lifetime and expected ownership.
- **Asymmetric conversions:** some `host_to_win32` functions only handle specific sub-extensions (not full round-trip parity).
- **Nested structure complexity:** deep chains (graphics/raytracing/video) increase risk of missed field or wrong count propagation.
- **Handle assumptions:** unwrap/lookups assume valid wrapped handles; invalid inputs could fail hard.
- **`Unexpected pNext` paths:** several structs explicitly reject extra chain elements, potentially dropping newer extension metadata.

**Study notes**
- Treat this region as mostly generated/mechanical marshaling code; verify by pattern, not one-off logic.
- For debugging a feature, trace:
  1. top-level `convert_*CreateInfo*`
  2. `pNext` `sType` branch presence
  3. nested array converter correctness and counts
  4. reverse conversion if output data is expected.
- Missing functionality often starts with absent `sType` case or incomplete reverse path rather than core Vulkan call logic.
