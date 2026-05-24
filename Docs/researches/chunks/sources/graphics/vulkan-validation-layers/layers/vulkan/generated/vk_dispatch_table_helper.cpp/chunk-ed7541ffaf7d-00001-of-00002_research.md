## CHUNK Notes: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/vk_dispatch_table_helper.cpp` (bytes 0-262144)

### Purpose
- Generated helper for Vulkan Validation Layers dispatch wiring.
- Provides:
  - No-op/`VK_SUCCESS` fallback stubs for many optional/promoted extension commands.
  - API-to-core-promotion map (`GetApiPromotedMap`).
  - API-to-required-extension map (`GetApiExtensionMap`).
  - Runtime check for whether an API is legally enabled (`ApiParentExtensionEnabled`).
  - Device dispatch-table initialization (`layer_init_device_dispatch_table`) via `vkGetDeviceProcAddr`.

### Important Symbols / Configuration
- `Stub*` functions: one per API; return safe defaults (`VK_SUCCESS`, `0`, `VK_FALSE`, or empty body).
- `GetApiPromotedMap()`: maps command names to Vulkan core versions (`VK_VERSION_1_1` … `1_4` in this chunk).
- `GetApiExtensionMap()`: maps command names to one or more `vvl::Extension` enum requirements.
- `ApiParentExtensionEnabled(...)`:
  - Checks promoted core version enablement via `GetDeviceVersionMap`.
  - Checks both device and instance extension state for extension-backed APIs.
  - Accepts `kEnabledByCreateinfo` and `kEnabledByInteraction`.
- `layer_init_device_dispatch_table(...)`:
  - `memset` zeroes table, then fills function pointers from `gpa(device, "vk...")`.
  - For many entries, if `nullptr`, assigns corresponding `Stub*`.
- Compile-time feature gates:
  - Platform macros like `VK_USE_PLATFORM_WIN32_KHR`, `VK_USE_PLATFORM_XCB_KHR`, etc.
  - `VK_ENABLE_BETA_EXTENSIONS` for provisional APIs.

### Dependencies
- Includes:
  - `vk_dispatch_table_helper.h`
  - `vk_extension_helper.h`
- Relies on:
  - Vulkan PFN types and structs.
  - `DeviceExtensions` / `InstanceExtensions` metadata model.
  - `vvl::unordered_map`, `small_vector`, and `vvl::Extension` enum.
  - `assert` and extension-state fields in helper metadata.

### Integration Role
- Central bridge between Vulkan loader-provided proc addresses and validation-layer call path.
- Lets layer code invoke dispatch-table entries without null-checking every call site.
- Couples extension/version legality logic (`ApiParentExtensionEnabled`) with dispatch fallback behavior.

### Risks / Caveats
- Stub success can hide missing driver support if callers skip `ApiParentExtensionEnabled` checks.
- String-keyed maps (`std::string` API names) can introduce typo/maintenance fragility despite generation.
- Generated file: direct edits are overwritten; fixes must go through `dispatch_table_helper_generator.py`.
- Chunk is partial and ends mid-assignment (`table->CmdBindDescriptorB...`), so full init coverage is not visible here.

### Study Notes
- For behavior changes, inspect generator script first, not this file.
- Trace one API end-to-end:
  1. presence in promoted/extension map,
  2. enablement check path,
  3. dispatch-table load + stub fallback,
  4. downstream call site assumptions.
- Pay special attention to APIs with multiple parent extensions (OR semantics in current check).
