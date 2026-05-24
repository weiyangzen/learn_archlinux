## Chunk Notes: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (chunk-7c648919a0bf-00007-of-00013)

### Purpose
This chunk is part of Wine’s Vulkan ABI bridge code that converts Vulkan structs between Windows-facing 32-bit layouts (`*32`) and host/native Vulkan layouts, especially for deep `pNext` chains in capability query structs.

### Important symbols / configuration
- `convert_VkPhysicalDeviceFeatures2_win32_to_host` and `convert_VkPhysicalDeviceFeatures2_host_to_win32`  
  - Massive `switch (sType)` mappers for many core/EXT/KHR/NV/etc feature structs.
  - Win32→host path allocates new host-side extension nodes with `conversion_context_alloc`.
  - Host→win32 path finds preexisting 32-bit nodes with `find_next_struct32` and fills fields.
- `UlongToPtr(...)`  
  - Used to decode 32-bit pointer fields (`pNext`, nested pointers) in win32 structs.
- `FIXME("Unhandled sType ...")` / `FIXME("Unexpected pNext")`  
  - Defensive diagnostics for unsupported chain elements or unexpected nested chains.
- `_WIN64` blocks  
  - Separate conversion logic for win64-host cases where pointer packing differs from win32 thunk path.
- Additional conversion clusters in this chunk:
  - `VkFormatProperties2`, `VkImageFormatProperties2`, `VkPhysicalDeviceImageFormatInfo2`
  - `VkPhysicalDeviceMemoryProperties2`
  - Array helpers (e.g., fragment shading rate / optical flow arrays)
  - Basic struct-copy converters (`VkPhysicalDeviceLimits`, `VkPhysicalDeviceProperties`)

### Dependencies
- Vulkan type universe (many extension structs and `VkStructureType` values).
- Wine thunk helpers/macros:
  - `conversion_context_alloc`
  - `find_next_struct32`
  - `UlongToPtr`
  - `FIXME`
- Other local converters (e.g., `convert_VkVideoProfileInfoKHR_array_win32_to_host`).

### Integration role
This code sits on the Vulkan call boundary in Wine’s `winevulkan` thunk layer. It ensures query/create structs with chained extension data are ABI-correct when crossing between guest Windows app memory layout and host Vulkan driver expectations.

### Risks
- High maintenance drift: manual `sType` switch tables can lag new Vulkan extensions.
- Chain-shape assumptions: host→win32 relies on `find_next_struct32`; missing expected node could break conversion.
- Pointer-field risk: some pointer members are forwarded directly or converted shallowly; correctness depends on call lifetime and memory ownership assumptions.
- Inconsistent handling policy:
  - Some win32→host paths `FIXME` on unknown `sType`.
  - Some host→win32 defaults silently ignore unknown nodes.

### Study notes
- Treat this as generated-pattern code: validate by symmetry between win32→host and host→win32 for each `sType`.
- Prioritize auditing structs with nested pointers/arrays (`pProfiles`, `pFixedRateFlags`, etc.) since they are most error-prone.
- For future updates, diff against Vulkan header `sType` additions and check both conversion directions.
