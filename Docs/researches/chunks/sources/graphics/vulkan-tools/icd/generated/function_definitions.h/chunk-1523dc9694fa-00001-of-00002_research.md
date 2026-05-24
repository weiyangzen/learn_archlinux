## CHUNK Notes: `sources/graphics/vulkan-tools/icd/generated/function_definitions.h` (bytes 0-262144)

### Purpose
- Generated implementation body for a **mock Vulkan ICD** (`namespace vkmock`), covering a very large set of core + KHR/EXT/NV/AMD/etc entrypoints.
- Primary role is test-oriented behavior: return deterministic handles/capabilities, emulate minimal object lifecycles, and satisfy loader/validation-layer call paths.

### Important symbols and configuration
- Global/mock state usage (from `mock_icd.h`): `global_unique_handle`, `CreateDispObjHandle`, `DestroyDispObjHandle`, `global_lock`, maps like `physical_device_map`, `queue_map`, `buffer_map`, `image_memory_size_map`, `swapchain_image_map`, `display_map`.
- Loader handshake gates:
  - `CreateInstance()` returns `VK_ERROR_INCOMPATIBLE_DRIVER` when `loader_interface_version <= 4`.
  - `GetInstanceProcAddr()` resets `loader_interface_version` if negotiation not called.
- Capability hardcoding patterns:
  - Broad “everything supported” booleans (`SetBoolArrayTrue`, many `VK_SUCCESS` stubs).
  - Fixed memory/format/queue family values, fixed IDs (`vendorID = 0xba5eba11`), fixed sizes/alignment.
- `pNext` chain mutation heavily used via `lvl_find_mod_in_chain` / `lvl_find_in_chain` for feature/property extension structs.
- Platform-conditional entrypoints guarded by macros like `VK_USE_PLATFORM_XLIB_KHR`, `VK_USE_PLATFORM_WIN32_KHR`, `VK_USE_PLATFORM_FUCHSIA`, `VK_ENABLE_BETA_EXTENSIONS`.

### Dependencies
- Direct includes: `mock_icd.h`, `function_declarations.h`.
- Depends on Vulkan headers/types, extension structs, and compile-time platform macros.
- Assumes global mutable maps and lock/type aliases are defined externally.

### Integration role
- Acts as the concrete dispatch implementation behind function declarations/map lookup (`name_to_funcptr_map`), enabling loader + validation tests without real GPU driver behavior.
- Bridges many core/KHR aliases by forwarding (for example core `Get*2` calling `*KHR` variants and vice versa), improving API surface completeness for tests.

### Risks / caveats observed in this chunk
- **Generated file**: manual edits are fragile and likely overwritten.
- Many functions are no-op success paths; can mask real-world failures and produce false confidence.
- Concurrency is inconsistent: many functions lock `global_lock`, many read/modify shared state without obvious locking.
- Several semantics are intentionally unrealistic (fake counts/flags/formats), which can break tests expecting stricter spec behavior.
- Suspicious implementation details:
  - `DestroySwapchainKHR()` clears all `swapchain_image_map` entries, not just target swapchain.
  - `GetPhysicalDeviceSurfaceFormats2KHR()` appears to write `pSurfaceFormats[1].pNext` in both branches (likely typo).
  - `GetPipelineBinaryDataKHR()` uses `memset(..., 0xABCD, ...)` (effective byte fill is truncated).
- Handle model mixes integer-like and pointer-like casts; misuse could hide lifetime/type issues.
- `MapMemory` allocates host memory per map call, with simplified size handling and no true backing memory model.

### Study notes
- Read this file as a **behavior catalog** for mock ICD tests, not production driver logic.
- Best approach for deeper research:
  1. Track object lifecycle families (`Create*`/`Destroy*`) and associated maps.
  2. Track property/feature query paths and `pNext` chain writes.
  3. Track alias-forwarding pairs (core vs KHR/EXT) to understand which path is canonical.
- This chunk ends mid-function (`LatencySleepNV`), so extension coverage continues in chunk 2.
