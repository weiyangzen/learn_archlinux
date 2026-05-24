# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_not_present.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_not_present.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_not_present.cpp/chunk-0700e8f8993c-00001-of-00002_research.md` |
| 2 | 262144-296963 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_not_present.cpp/chunk-0700e8f8993c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0700e8f8993c-00001-of-00002`

## CHUNK Notes — `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_not_present.cpp` (chunk-0700e8f8993c-00001-of-00002)

### Purpose
This generated C++ file implements `vvl::DispatchInstance::ReportErrorFeatureNotPresent(...)`, which builds a detailed message listing requested Vulkan device features that are unsupported by the selected `VkPhysicalDevice`.

### Important symbols / configuration
- `DispatchInstance::ReportErrorFeatureNotPresent(VkPhysicalDevice, const VkDeviceCreateInfo&)`
- `vku::FindStructInPNextChain<VkPhysicalDeviceFeatures2>()` to discover core feature requests in `pNext`.
- `DispatchGetPhysicalDeviceFeatures` for Vulkan 1.0 `VkPhysicalDeviceFeatures`.
- `DispatchGetPhysicalDeviceFeatures2` for extension/core feature structs in the `pNext` chain.
- `vku::InitStructHelper()` for zero-init + `sType` initialization of queried support structs.
- Large `switch (current->sType)` over many `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_*_FEATURES*` values.
- Compile-time guards: `VK_ENABLE_BETA_EXTENSIONS`, platform guards like `VK_USE_PLATFORM_ANDROID_KHR`, `VK_USE_PLATFORM_SCREEN_QNX`.

### Dependencies
- Includes:
  - `chassis/dispatch_object.h`
  - `generated/dispatch_functions.h`
  - `error_message/error_location.h`
- Relies on Vulkan headers/types (`VkPhysicalDevice*Features*`, `VkBaseInStructure`, `VkStructureType`).
- Relies on generated dispatch helpers and `vku` utility helpers from validation-layer infrastructure.

### Integration role
- Acts as diagnostics glue between device-creation feature requests (`VkDeviceCreateInfo`) and physical-device capability queries.
- Converts boolean mismatches (`requested == true && supported == false`) into human-readable per-feature lines.
- Supports a very broad extension surface (vendor, KHR, EXT, ARM, NV, QCOM, etc.), so this function is central for actionable `VK_ERROR_FEATURE_NOT_PRESENT` reporting.
- This chunk shows message construction; final emission path is not visible in this partial view.

### Risks / caveats
- File is generated; manual edits will be lost.
- Very large switch can become stale if generation pipeline lags behind spec/header updates.
- Repeated `DispatchGetPhysicalDeviceFeatures2` calls inside each case may be computationally noisy on large `pNext` chains (simple but not batched).
- Uses `reinterpret_cast` per `sType`; correctness depends on valid caller-provided `pNext` chain contents.
- Core/alias feature structs (for similar capabilities) may create duplicate-looking report lines.
- Compile guards can hide checks depending on build flags/platform.

### Study notes
- For authoritative behavior changes, inspect generator: `feature_not_present.py` (mentioned in header).
- Read chunk `00002` to confirm:
  - how `ss` is finalized and emitted,
  - presence/absence of default handling for unknown `sType`,
  - whether deduplication or additional formatting exists.
- Useful follow-up: map this function to the exact `vkCreateDevice` failure handling path in the chassis/validation error-reporting flow.

### Chunk 2: `chunk-0700e8f8993c-00002-of-00002`

### `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_not_present.cpp` (chunk `00002/00002`)

- **Purpose**
  - This chunk is the tail of `ReportErrorFeatureNotPresent`: it validates requested device feature structs in the `pNext` chain against actual GPU support and accumulates human-readable “is not supported” lines.
  - At the end, it emits a single validation-layer warning for `vkCreateDevice` via `LogWarning("WARNING-vkCreateDevice-FeatureNotPresent", ...)`.

- **Important symbols/configuration**
  - `current`: interpreted per `sType` in a large `switch`.
  - `features_2` + `DispatchGetPhysicalDeviceFeatures2(gpu, &features_2)`: per-case capability query path.
  - `vku::InitStructHelper()`: initializes each `VkPhysicalDevice*Features*` “supported” struct.
  - `enabling`: `reinterpret_cast` to the matching feature struct type; each requested boolean is compared against `supported`.
  - `ss` (`std::stringstream`): collects all unsupported feature messages before one final warning log.
  - Covered families here include video encode/video maintenance, Vulkan core feature bundles (`VkPhysicalDeviceVulkan11/12/13/14Features`), memory model, workgroup layout, YCbCr variants, and zero-initialize features.

- **Dependencies**
  - Vulkan feature structs and `VK_STRUCTURE_TYPE_*` enums from generated Vulkan headers.
  - Validation-layer helpers/utilities: `vku::InitStructHelper`, `DispatchGetPhysicalDeviceFeatures2`, `Location`, `vvl::Func::vkCreateDevice`, `LogWarning`.

- **Integration role**
  - Acts as a generated compatibility gate during device creation diagnostics: catches “requested but unsupported” feature bits and reports them in one place.
  - Complements API-level feature negotiation by providing explicit, per-bit feedback for debugging configuration mismatches.

- **Risks / limitations**
  - Repeated `DispatchGetPhysicalDeviceFeatures2` per struct case is verbose and potentially redundant (though typically acceptable at device-creation time).
  - High maintenance surface (many feature bits/structs); generation quality is critical to avoid omissions.
  - Duplicate semantic checks can appear across promoted/alias features (example patterns: memory model and zero-init features in multiple structs), which may produce repeated-style messages.
  - Unknown/unhandled `sType` values fall through `default` silently.

- **Study notes**
  - When debugging startup warnings, grep for `WARNING-vkCreateDevice-FeatureNotPresent` and inspect the aggregated message text.
  - Treat this file as generated output; durable changes should usually be made in the generator/templates, not directly in this `.cpp`.
  - This chunk confirms the warning pathway (not hard-fail) and the coverage expansion through Vulkan 1.4-era feature structs.
