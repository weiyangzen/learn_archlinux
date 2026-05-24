## CHUNK Notes: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (bytes `1310720-1572864`)

### Purpose
This chunk is part of Wine’s Vulkan ABI bridge layer, focused on struct marshalling between Windows guest layouts (`*32`, some win64 paths) and host Vulkan layouts. It mainly converts request/response structs and `pNext` chains for many Vulkan extensions/features.

### Important symbols and configuration
- Core conversion patterns:
  - `convert_*_win32_to_host(...)`
  - `convert_*_host_to_win32(...)`
  - `convert_*_array_win32_to_host(...)` / reverse array helpers
- Allocation/context plumbing:
  - `conversion_context_alloc(ctx, ...)` for temporary converted objects.
  - `find_next_struct32(...)` for writing back into existing win32 `pNext` chains.
- Pointer and handle bridging:
  - `UlongToPtr(...)`, `PtrToUlong(...)` for 32-bit pointer fields.
  - Handle remapping via helpers like `vulkan_swapchain_from_handle(...)`, `vulkan_device_memory_from_handle(...)`.
- Conditional build paths:
  - `#ifdef _WIN64` paths exist for native 64-bit guest handling (often simpler / pass-through `pNext`).
- Defensive logging:
  - `FIXME("Unexpected pNext\n")`
  - `FIXME("Unhandled sType %u.\n", ...)` for unsupported chain entries.

### Dependencies
- Vulkan type system and extension enums (`VK_STRUCTURE_TYPE_*`, `Vk*` structs).
- Wine utility/macros for pointer conversion and debug logging.
- Wine Vulkan object wrappers for host-handle extraction.
- Conversion context lifetime management (assumed external).

### Integration role
- Sits on the call boundary between Windows Vulkan apps and Linux host drivers.
- Ensures ABI-safe translation of:
  - base structs (`sType`, `pNext`, scalar fields),
  - nested pointer fields,
  - extension-heavy `pNext` chains,
  - outbound write-back structs for query APIs.
- The large `VkPhysicalDeviceFeatures2_win32_to_host` switch is a key compatibility surface for feature-query/create flows across many Vulkan extensions.

### Risks / gaps observed in this chunk
- Several converters are effectively stubs/incomplete:
  - `convert_VkDeviceFaultAddressInfoKHR_array_win32_to_host(...)` allocates but does not copy elements.
  - `convert_VkDeviceFaultVendorInfoKHR_array_win32_to_host(...)` same pattern.
  - `convert_VkPresentStageTimeEXT_array_win32_to_host(...)` same pattern.
  - `convert_VkPartitionedAccelerationStructureInstancesInputNV_host_to_win32(...)` empty body.
- Many functions reject/ignore unexpected `pNext`; unsupported chains only emit `FIXME`, which can silently reduce feature behavior.
- Heavy manual/generated switch logic is high-maintenance; missing new `sType`s can cause partial feature exposure.
- Repeated `count = 1` conversions for pointer members are intentional in many cases, but easy to misuse if source semantics change.

### Study notes
- Prioritize auditing stubbed array converters and empty bodies; these are likely correctness bugs, not just missing extension support.
- Cross-check this chunk with neighboring chunks for corresponding reverse-direction coverage (symmetry often reveals missing fields).
- For regression triage, grep `FIXME("Unhandled sType` and correlate with app-required extensions.
- Treat `VkPhysicalDeviceFeatures2` conversion coverage as a critical compatibility map for modern titles/drivers.
