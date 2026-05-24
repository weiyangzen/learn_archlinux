## Chunk Notes: [vulkan_thunks.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c) (bytes 524288–786432)

### Purpose
This chunk is a large marshaling layer for Wine Vulkan thunking, mainly converting Windows-side Vulkan structs (`*32` and some Win64 handle forms) into host Vulkan structs before driver calls, plus a smaller reverse path for feedback fields (`host_to_win32`).

### Important symbols and configuration
- Core pattern:
  - `convert_<VkType>_win32_to_host(...)`
  - `convert_<VkType>_array_win32_to_host(...)`
  - extension-chain walkers on `pNext` via `VkBaseInStructure32` + `switch (sType)`
- Memory/context:
  - `conversion_context_alloc(ctx, ...)` for per-call temporary converted objects/arrays.
- Pointer/handle bridge:
  - `UlongToPtr`, `PtrToUlong`
  - handle mapping helpers like `vulkan_command_buffer_from_handle(...)`, `vulkan_physical_device_from_handle(...)`.
- Diagnostics/fallback:
  - `FIXME("Unhandled sType %u.\n", ...)`
  - `FIXME("Unexpected pNext\n")`
- Build split:
  - `#ifdef _WIN64` variants for native-width Windows structs.

### Dependencies
- Vulkan core + many extension structs/enums (`VK_STRUCTURE_TYPE_*`, ray tracing, descriptor buffer, video, ARM data graph, etc.).
- Wine runtime/helpers/macros (`FIXME`, pointer helpers, handle translation wrappers).
- Assumes paired 32-bit mirror struct definitions exist for each supported Vulkan struct.

### Integration role
This code sits on the ABI boundary between guest app ABI and host driver ABI. It ensures:
- pointer width adaptation (32-bit guest pointers to host pointers),
- nested array conversion,
- `pNext` chain reconstruction for extension structs,
- selective back-propagation for mutable output-side data (e.g., pipeline creation feedback).

### Risks and correctness hotspots
- **Potential incomplete copy bug:** `convert_VkPipelineCreationFeedback_array_win32_to_host()` allocates output but does not copy fields from input; downstream code may read uninitialized feedback structs.
- **Extension coverage drift:** unknown `sType` only logs `FIXME`; new Vulkan extensions can silently lose behavior.
- **`pNext` strictness mismatch:** many converters reject any `pNext` (`Unexpected pNext`), which can break apps using valid but unimplemented extension chains.
- **Selector union handling:** `convert_VkDescriptorMappingSourceDataEXT_win32_to_host()` uses multiple `if` checks (not `else if`); correct only if `selector` is guaranteed single-valued, risky if treated as flags.
- **Shallow pointer forwarding:** several fields are passed as raw pointers (`UlongToPtr`) without deep copy; lifetime/ownership assumptions must match call boundaries.

### Study notes
- The file appears largely generated from Vulkan registry metadata, then patched for Wine-specific handle conversion.
- Good review strategy:
  1. Compare each `pNext` switch against current Vulkan extension sets used by wrapped entry points.
  2. Audit all `FIXME("Unexpected pNext")` cases for now-valid extension chains.
  3. Verify host-to-win32 back-copy paths for all structs containing output pointers/feedback.
  4. Add targeted tests around complex chains (descriptor mapping EXT, pipeline creation feedback, data graph ARM, video profile chains).
