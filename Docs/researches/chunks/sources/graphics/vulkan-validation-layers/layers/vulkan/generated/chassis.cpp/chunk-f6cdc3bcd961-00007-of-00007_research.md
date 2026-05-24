## CHUNK Notes: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp` (`chunk-f6cdc3bcd961-00007-of-00007`)

### Purpose
This chunk is the tail of the generated Vulkan layer “chassis” dispatch code. It implements many API entrypoints (EXT/KHR/ARM/NV/platform-specific), each wrapping driver dispatch with validation-layer hooks, then finishes with the global name→function-pointer registry and exported loader-facing symbols.

### Important symbols/configuration
- Common call pipeline per API:
  - `PreCallValidate*` (can short-circuit via `skip`)
  - `PreCallRecord*`
  - `Dispatch_*` (actual downstream driver call)
  - `PostCallRecord*`
- Core helper objects/macros:
  - `vvl::GetDispatchDevice(...)`, `vvl::GetDispatchInstance(...)`
  - `ErrorObject`, `RecordObject`
  - `VVL_ZoneScoped`, `VVL_ZoneScopedN(...)` (profiling spans)
- Hook storage/selection:
  - `device_dispatch->intercept_vectors[InterceptId...]`
  - `instance_dispatch->object_dispatch` (instance/physical-device paths)
- Platform/feature gates:
  - `#ifdef VK_USE_PLATFORM_OHOS`, `VK_USE_PLATFORM_METAL_EXT`, `VK_USE_PLATFORM_UBM_SEC`, etc.
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS`
- Dispatch registry:
  - `GetNameToFuncPtrMap()` returns static `unordered_map<string, function_data>`
  - maps Vulkan command strings to `{kFuncTypeInst|kFuncTypeDev|kFuncTypePdev, function ptr}`

### Dependencies
- Vulkan loader/layer ABI (`vkGetInstanceProcAddr`, `vkGetDeviceProcAddr`, `vk_layerGetPhysicalDeviceProcAddr`).
- Generated intercept IDs and virtual hook methods on validation objects.
- Build-time platform macros controlling which commands exist.
- C++ runtime (`unordered_map`, `string`, `assert`).

### Integration role
- Acts as the central glue layer between Vulkan loader calls and validation modules.
- Ensures every registered command has a uniform validation/record/dispatch lifecycle.
- `GetNameToFuncPtrMap` is the lookup backbone for proc-address resolution and command interception coverage.
- Exports (`extern "C"`) provide the canonical entrypoints expected by the Vulkan loader, including interface negotiation (`vkNegotiateLoaderLayerInterfaceVersion`).

### Risks
- Generated file: manual edits are fragile and can be overwritten.
- Registry correctness risk: missing/mismatched map entries can make APIs unresolvable.
- Platform macro mismatch can silently drop command support at build time.
- Return-on-validation-failure varies by return type (`VK_ERROR_VALIDATION_FAILED_EXT`, `VK_FALSE`, `0`, or `return;`), so incorrect wrapper typing would be high-impact.
- Comment notes symbol consistency requirement with `/DEF` and version scripts; drift can break linkage on some platforms.

### Study notes
- For any new Vulkan command, verify all of:
  - wrapper function generation,
  - correct `InterceptId*` hooks,
  - `GetNameToFuncPtrMap` entry,
  - loader-export visibility/symbol-list alignment.
- This chunk is a good reference for uncommon return-path patterns (non-`VkResult` commands) and platform-conditional command plumbing.
