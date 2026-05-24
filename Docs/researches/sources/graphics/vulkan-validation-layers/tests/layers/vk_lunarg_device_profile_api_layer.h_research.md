# Research: sources/graphics/vulkan-validation-layers/tests/layers/vk_lunarg_device_profile_api_layer.h

Source group: `group-022104-7506d6863f5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/layers/CMakeLists.txt`
- **Purpose:** Builds the test-only Vulkan layer module `VkLayer_device_profile_api` and stages it next to the validation layer binary for easy local test execution.
- **Important config/symbols:** `add_library(... MODULE)`, `target_sources(...)`, `target_link_libraries(... VkLayer_utils)`, platform export control (`.def` on Windows, `.map` version script on Linux, `.dylib` suffix on macOS), warning suppressions, `configure_file(...)` for manifest JSON, post-build `copy_if_different`.
- **Dependencies:** `VkLayer_utils`, `${VVL_SOURCE_DIR}/layers/utils/vk_layer_extension_utils.cpp`, `${VVL_SOURCE_DIR}/layers/external`, and a target named `vvl` for copy destination.
- **Integration role:** Connects compiled layer binary + generated JSON manifest so Vulkan loader can discover this layer during validation tests.
- **Risks:** Assumes `vvl` target exists; aggressive warning disables may hide real issues; export list must stay synced with C++ exports.
- **Study notes:** The generated `library_path` is platform-relative (`./lib...so`, `.\...dll`), so runtime layout is intentional and test-environment dependent.

### `sources/graphics/vulkan-validation-layers/tests/layers/VkLayer_device_profile_api.def`
- **Purpose:** Windows export definition file for the layer DLL.
- **Important symbols:** Exports only `vkGetInstanceProcAddr`, `vkEnumerateInstanceLayerProperties`, `vkEnumerateInstanceExtensionProperties`, `vkNegotiateLoaderLayerInterfaceVersion`.
- **Dependencies:** Consumed by linker via `/DEF:` from CMake.
- **Integration role:** Ensures loader-visible ABI on Windows matches Vulkan layer entrypoint expectations.
- **Risks:** Any mismatch with actual exported C symbols in `device_profile_api.cpp` or non-Windows export scripts causes platform-specific load failures.
- **Study notes:** Export surface is intentionally minimal; dispatch to other functions happens through `vkGetInstanceProcAddr`.

### `sources/graphics/vulkan-validation-layers/tests/layers/VkLayer_device_profile_api.json.in`
- **Purpose:** Template for Vulkan layer manifest generated at build time.
- **Important config:** Layer name `VK_LAYER_LUNARG_device_profile_api`, `type: GLOBAL`, `library_path` placeholder, API version `1.4.352`, implementation version `2`, and declared device extension entrypoints for limit/property override APIs.
- **Dependencies:** `@JSON_LIBRARY_PATH@` substituted by CMake.
- **Integration role:** Loader discovery/metadata contract for this layer in tests.
- **Risks:** Hardcoded API/implementation versions can drift from codebase expectations; extension naming here must remain consistent with test callers.
- **Study notes:** Manifest declares extension command names even though dispatching is implemented through layer proc-addr hooks.

### `sources/graphics/vulkan-validation-layers/tests/layers/device_profile_api.cpp`
- **Purpose:** Implements a Vulkan instance layer that can override physical-device limits/features/format/properties for testing validation behavior.
- **Important symbols/configuration:**  
  `global_lock`; `layer_data` cache (properties, features, format maps, dispatch table, selected `Properties2` pNext state); `device_profile_api_dev_data_map`; helper templates `GetLayerDataPtr`/`FreeLayerDataPtr`; override setters/getters (`SetPhysicalDeviceLimitsEXT`, `SetPhysicalDeviceFormatProperties*EXT`, `SetPhysicalDeviceFeaturesEXT`, `SetPhysicalDeviceProperties2EXT`); core hooks (`CreateInstance`, `DestroyInstance`, `GetInstanceProcAddr`, `GetPhysicalDeviceProcAddr`); exported C ABI entrypoints plus `vkNegotiateLoaderLayerInterfaceVersion`.
- **Dependencies:** Vulkan loader layer-chain utilities (`GetChainInfo`, negotiation struct/macros), generated dispatch table helper, `utils/dispatch_utils.h`, `vulkan/utility/vk_struct_helper.hpp` for pNext utilities.
- **Integration role:** Sits between loader and ICD for test runs, caching baseline physical-device state and serving modified values to validation code paths.
- **Risks:**  
  Lazy `GetLayerDataPtr` allocation can hide invalid-handle paths and create state unexpectedly.  
  `DestroyInstance` uses `GetLayerDataPtr`, so null-check is effectively dead and may fabricate data if misused.  
  Global mutex simplifies safety but is coarse-grained.  
  `Properties2` override currently handles only `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_BLEND_OPERATION_ADVANCED_PROPERTIES_EXT`.  
  Local PFN typedef for `PFN_vkSetPhysicalDeviceFeaturesEXT` appears type-inconsistent (`VkFormatProperties2`) and can confuse maintenance.
- **Study notes:** The layer preserves original query ability (`GetOriginal*EXT`) and supports both legacy and KHR aliases for some Vulkan property queries via `GetInstanceProcAddr`.

### `sources/graphics/vulkan-validation-layers/tests/layers/libVkLayer_device_profile_api.map`
- **Purpose:** ELF symbol version script controlling exported symbols on non-Windows.
- **Important symbols:** Same four global exports as `.def`; all others forced local.
- **Dependencies:** Passed through linker option `--version-script` in CMake.
- **Integration role:** Keeps Linux/ELF ABI export surface aligned with Vulkan layer loader contract.
- **Risks:** Drift from `.def`/C++ exports causes platform divergence.
- **Study notes:** Combined with explicit `extern "C"` wrappers and visibility attribute for cross-platform consistency.

### `sources/graphics/vulkan-validation-layers/tests/layers/vk_lunarg_device_profile_api_layer.h`
- **Purpose:** Public header declaring extension name macro and PFN typedefs for this test layer’s custom APIs.
- **Important symbols:** `DEVICE_PROFILE_API_EXTENSION_NAME`, PFN typedefs for Set/Get physical-device limits, format properties, features, and `Properties2`.
- **Dependencies:** Vulkan core header `vulkan/vulkan.h`; C/C++ linkage guards.
- **Integration role:** Lets tests compile against function-pointer types and extension naming used to call layer-specific APIs.
- **Risks:** Potential drift from implementation signatures/names; some typedef style inconsistencies (`PFN_VkSet...` capitalization, by-value `const` structs) reduce clarity.
- **Study notes:** Header-level extension name and JSON-declared extension naming should be checked together when diagnosing loader/call-resolution issues.

