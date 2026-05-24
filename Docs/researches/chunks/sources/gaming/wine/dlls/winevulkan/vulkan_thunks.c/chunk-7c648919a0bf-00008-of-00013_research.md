### CHUNK Notes: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (`chunk-7c648919a0bf-00008-of-00013`)

**Purpose (partial view)**
- This chunk is a large part of Wine Vulkan thunk marshalling for `VkPhysicalDeviceProperties2`-family `pNext` chains.
- It translates property structs across ABI boundaries: host ↔ Win64 and host ↔ Win32 (WOW64), including nested layered-API property arrays.

**Important symbols / configuration**
- Compile guards: `_WIN64` blocks separate Win64-specific conversion paths from generic/Win32 paths.
- Core helpers:
  - `conversion_context_alloc(ctx, sizeof(...))`: allocates converted nodes while building host-side chains.
  - `find_next_struct(...)` / `find_next_struct32(...)`: locates preexisting destination `pNext` nodes by `sType`.
  - `UlongToPtr(...)`: converts 32-bit pointer fields to host pointers in Win32->host paths.
- Key functions visible here:
  - `convert_VkPhysicalDeviceProperties2_host_to_win64`
  - `convert_VkPhysicalDeviceProperties2_win32_to_host`
  - `convert_VkPhysicalDeviceProperties2_host_to_win32`
  - `convert_VkPhysicalDeviceLayeredApiPropertiesKHR_{win32_to_host,host_to_win32,host_to_win64}`
  - Array helpers for layered API properties conversion.
- Pattern: giant `switch (in_header->sType)` per direction, with per-struct field-by-field copies.

**Dependencies**
- Vulkan core and many extension structs (`VK_STRUCTURE_TYPE_*`), including newer/optional vendor extensions.
- Wine base thunk types for 32-bit variants (`...32` structs, `VkBaseInStructure32`, `VkBaseOutStructure32`).
- Correctly preconstructed destination `pNext` layouts for host->win conversions (required by `find_next_struct*`).

**Integration role**
- This is critical plumbing between Windows Vulkan app ABI and Linux host Vulkan driver ABI.
- Ensures physical-device capability/property queries preserve expected structure layout and contents across bitness/ABI boundaries.
- Supports layered API metadata (`VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_LAYERED_API_PROPERTIES_LIST_KHR`) including recursive property conversion.

**Risks / fragility**
- `default` branches with `FIXME("Unhandled sType ...")` mean unknown/new extension structs are dropped, causing silent feature loss.
- Heavy manual copy surface is drift-prone when Vulkan adds fields/sTypes; missing one field can produce subtle capability mismatches.
- Some pointer fields are shallow-copied (`pCopySrcLayouts`, `pCopyDstLayouts`), so correctness depends on caller lifetime/ownership assumptions.
- Count-driven copies trust incoming counts; malformed inputs could stress conversion code paths.

**Study notes**
- Treat this code as a bidirectional schema map, not business logic.
- Verify parity in three directions for any added sType: `win32->host`, `host->win32`, and (where relevant) `host->win64`.
- For debugging missing Vulkan features under Wine, first check whether the extension `sType` appears in all relevant switches and whether all fields are copied.
