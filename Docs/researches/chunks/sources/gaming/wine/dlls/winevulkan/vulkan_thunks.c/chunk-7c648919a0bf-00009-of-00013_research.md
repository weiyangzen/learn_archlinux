## `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (chunk `00009/00013`)

### Purpose
This chunk is part of Wine’s Vulkan thunk conversion layer, translating Vulkan structs between Win32 client ABI layouts (`*32` structs, 32-bit pointers/handles) and host-side Vulkan structs used by the Unix driver. It heavily handles `pNext` chains and array marshalling for query/result paths.

### Important symbols and patterns
- `find_next_struct32(...)`: Locates already-allocated Win32 extension nodes when writing host results back to Win32 memory.
- `conversion_context_alloc(ctx, ...)`: Central allocator for temporary converted host-side structs/arrays; avoids ad-hoc malloc/free.
- `UlongToPtr(...)` / `PtrToUlong(...)`: Pointer-width bridge for 32-bit pointer fields.
- Handle unwrapping/wrapping helpers:
  - `vulkan_semaphore_from_handle(...)`
  - `vulkan_device_memory_from_handle(...)`
  - `vulkan_swapchain_from_handle(...)`
  - `vulkan_fence_from_handle(...)`
  - `wine_vk_unwrap_handle(...)`
- Repeated converter families:
  - `*_win32_to_host`, `*_host_to_win32`
  - `*_array_win32_to_host`, `*_array_host_to_win32`
  - “unwrapped host” variants for paths that must pass raw handles/pointers.

### Configuration/ABI split
- Extensive `#ifdef _WIN64` duplication: separate conversion paths for 64-bit callers vs 32-bit callers.
- `pNext` handling is explicit per `sType`; known extensions are allocated/copied, unknown ones often trigger `FIXME("Unhandled sType ...")`.
- Many input converters set `out->pNext = NULL` and emit `FIXME("Unexpected pNext")` for unsupported nested chains.

### Dependencies
- Vulkan core/extension struct definitions and constants (`VK_STRUCTURE_TYPE_*`).
- Wine Vulkan object model (host-handle lookup helpers).
- Internal conversion context/lifetime management.
- C runtime (`memcpy`) for fixed-size arrays/UUIDs and string fields.

### Integration role
This code sits on the critical boundary for:
- Physical device property queries (`VkPhysicalDevice*Properties*`).
- Queue family/surface capability discovery.
- Video encode/decode capability enumeration.
- Pipeline executable introspection structures.
- Sparse binding submit structures (`VkBindSparseInfo` chains).
- Present/submit flows (`VkPresentInfoKHR`, `VkSubmitInfo`, `VkSubmitInfo2`) with extension-rich `pNext`.

If these converters are wrong, Vulkan calls succeed but return corrupted caps/results, or submit/present with invalid handles/pointers.

### Risks and fragility
- Partial `pNext` coverage: unhandled extension structs silently degrade behavior (only `FIXME` logging).
- Pointer/array trust: counts and pointer fields are passed through with minimal validation.
- Wrapped vs unwrapped confusion: wrong helper choice can pass invalid host handles.
- Struct drift risk: very large manual switch/copy code is error-prone when Vulkan extensions evolve.
- Chunk ends mid-function (`convert_VkLatencySleepModeInfoNV_win32_to_host`), so local completeness is not guaranteed in this view.

### Study notes
- Track one full call path (e.g., `vkQueueSubmit2` or `vkQueuePresentKHR`) to map exactly where these converters are invoked.
- Audit `FIXME("Unhandled sType")` and `FIXME("Unexpected pNext")` sites first; they indicate current extension gaps.
- Compare wrapped vs unwrapped variants for the same struct family to avoid semantic mix-ups.
- For future maintenance, prioritize generator-based conversion for repetitive property/array structs to reduce manual drift.
