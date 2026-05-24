## `test_icd_helper.h` (chunk `00001/00002`) — Research Notes

### Purpose
- Generated helper header for a Vulkan **test ICD/layer shim** in `namespace icd`.
- Declares a very large surface of Vulkan entrypoints and builds lookup tables used to resolve/intercept functions by name.
- Acts as a generated contract between Vulkan loader-style dispatch and test ICD implementation files.

### Important symbols and configuration
- `instance_extension_map`: `std::unordered_map<std::string, uint32_t>` of instance extension name → spec version.
- `device_extension_map`: same pattern for device extensions; extremely broad coverage across core, KHR, EXT, vendor, and beta APIs.
- `name_to_func_ptr_map`: maps Vulkan function string names (e.g. `"vkCreateInstance"`) to local function pointers (e.g. `CreateInstance`).
- Hundreds of `static VKAPI_ATTR ... VKAPI_CALL ...` function declarations for core + extension commands.
- Compile-time feature gates:
  - Platform macros: `VK_USE_PLATFORM_XLIB_KHR`, `VK_USE_PLATFORM_WIN32_KHR`, `VK_USE_PLATFORM_ANDROID_KHR`, `VK_USE_PLATFORM_FUCHSIA`, etc.
  - Beta gates: `VK_ENABLE_BETA_EXTENSIONS`.

### Dependencies
- Standard: `<stdint.h>`, `<cstring>`, `<string>`, `<unordered_map>`.
- Vulkan ABI/types/macros: `<vulkan/vulkan.h>`.
- Relies on generated names/spec-version constants from Vulkan headers (e.g. `VK_KHR_*_EXTENSION_NAME`, `*_SPEC_VERSION`).

### Integration role
- Central registry for what this test ICD advertises and what symbols it can return via `vkGetInstanceProcAddr` / `vkGetDeviceProcAddr`.
- Likely consumed by generated/handwritten ICD implementation source that defines these declared functions.
- Supports loader/layer tests by exposing broad API coverage without manually maintaining per-command declarations.

### Risks / caveats
- File is generated (`DO NOT EDIT`), so manual edits will be overwritten; changes must go through `test_icd_generator.py`.
- Mismatch risk between:
  - declared functions vs actually implemented definitions,
  - map entries vs available platform macros,
  - Vulkan header version vs generator output.
- Uses `void*` in `name_to_func_ptr_map`; type safety depends on correct casting at call sites.
- Very large static maps can increase compile time and binary/data size.
- This chunk is truncated mid-map (`"vkGetPhysicalDeviceFor..."`), so full coverage cannot be confirmed from this partial view alone.

### Study notes
- For behavior analysis, next inspect:
  1. `test_icd_generator.py` (source of truth for generated content),
  2. corresponding `.cpp` implementation of declared entrypoints,
  3. code paths for `GetInstanceProcAddr`/`GetDeviceProcAddr` using `name_to_func_ptr_map`.
- Validate extension advertisement logic against tests that query `Enumerate*ExtensionProperties`.
- Treat this header as schema/registry, not business logic.
