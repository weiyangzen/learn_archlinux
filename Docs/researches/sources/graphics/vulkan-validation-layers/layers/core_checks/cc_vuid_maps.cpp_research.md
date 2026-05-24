# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_vuid_maps.cpp

Source group: `group-022021-a8e4b29d5d00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_vuid_maps.cpp`
- **Purpose:** Central VUID lookup table/logic for CoreChecks so validation code can report the correct spec VUID string based on `Location` + error enum, instead of hardcoding VUIDs at every callsite.
- **Important symbols/configuration:**  
  - `GetCopyBufferImageDeviceVUID`, `GetCopyBufferImageVUID`, `GetCopyImageVUID` map `CopyError` to VUIDs across multiple entrypoints (`vkCmd*`, host copy, KHR/EXT variants).  
  - `GetImageMipLevelVUID`, `GetImageArrayLayerRangeVUID`, `GetImageImageLayoutVUID` provide focused per-check VUID resolution.  
  - `GetSurfaceSupportVUID`, `GetRenderPassCompatibilityVUID`, `GetDispatchIndirectProtectVUID`, `GetBuildASVUID`, `GetSpirvInterfaceVariableVUID`, `GetDeviceAddressCommandVUID`, `GetDrawDispatchIndirectVUID` cover additional subsystems.  
  - Uses fallback strings like `UNASSIGNED-*` and `kVUIDUndefined` for unmapped/unreachable cases.
- **Dependencies:** `cc_vuid_maps.h` enums; `error_location` (`Location`, `Func`, `Struct`, `Field`); generated enum helpers; utility lookup helpers (`FindVUID`, `Key`, `IsValueIn`).
- **Integration role:** Called by validation routines (including WSI and other CoreChecks modules) to keep error reporting consistent with Vulkan spec revisions and entrypoint variants.
- **Risks:**  
  - High manual-maintenance surface: large switch/map blocks can drift from spec updates or miss new entrypoints.  
  - Some mappings intentionally return undefined/unassigned placeholders; if those paths become reachable, diagnostics degrade.  
  - Logic that rewrites `Struct` from `Func` before lookup is subtle and easy to regress.
- **Study notes:** When debugging “wrong VUID” reports, start here and verify `Location` normalization before map lookup; compare sibling mappings for KHR/EXT/2 variants for consistency.

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_vuid_maps.h`
- **Purpose:** Public interface for VUID mapping helpers used across core checks.
- **Important symbols/configuration:**  
  - Error enums: `CopyError`, `BuildASError`, `SubresourceRangeError`, `SpirvInterfaceVariableError`, `DeviceAddressCommandError`, `DrawDispatchIndirectError`.  
  - Function declarations returning VUID strings/chars (`Get*VUID(...)`) keyed by `Location` and error enum.
- **Dependencies:** Forward-declared `Location`; namespace `vvl`; consumed by multiple `core_checks` translation units.
- **Integration role:** Type-safe contract between validation logic and VUID resolver implementation; centralizes error taxonomy.
- **Risks:** Enum and implementation drift (`.h` vs `.cpp`) can silently break coverage or route to unassigned VUIDs; naming inconsistencies (e.g., mixed case in enum members) can reduce readability.
- **Study notes:** Treat this header as the index of “validation error classes” for core checks; useful starting point to find where each check family resolves to spec VUIDs.

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_wsi.cpp`
- **Purpose:** CoreChecks validation for WSI/surface/swapchain/present/acquire/display workflows, including many extension-specific paths.
- **Important symbols/configuration:**  
  - Swapchain creation path: `ValidateCreateSwapchain`, `ValidateSwapchainImageExtent`, `ValidateSwapchainPresentModesCreateInfo`, `ValidateSwapchainPresentScalingCreateInfo`, `GetSwapchainImpliedImageCreateInfo`.  
  - Present path: `PreCallValidateQueuePresentKHR` plus helpers (`ValidateImageAcquireWait`, `ValidatePresentRegions`, `ValidatePresentId`, `ValidatePresentId2`, `ValidateSwapchainPresentFenceInfo`, `ValidateSwapchainPresentModeInfo`, `ValidatePresentTimingsInfo`, `ValidateDisplayPresentInfo`, `ProcessPresentBatch`).  
  - Acquire/wait path: `ValidateAcquireNextImage`, `PreCallValidateAcquireNextImageKHR/2KHR`, `PreCallValidateWaitForPresentKHR/2KHR`.  
  - Surface support path in `core::Instance`: `ValidatePhysicalDeviceSurfaceSupport` and multiple `PreCallValidateGetPhysicalDeviceSurface*` wrappers.
  - Uses many feature/extension gates (`vk_khr_swapchain_maintenance1`, `presentId2`, `presentWait2`, platform macros, etc.).
- **Dependencies:**  
  - State tracker objects (`Surface`, `Swapchain`, `Image`, `Queue`, `Fence`, `Semaphore`, `Device/PhysicalDevice`).  
  - Dispatch queries (`GetPhysicalDeviceSurfaceCapabilities*`, display/surface property calls).  
  - Logging/location infra and VUID map helper (`GetSurfaceSupportVUID`).
- **Integration role:** Enforces cross-object runtime correctness for WSI operations and synchronizes validation with tracked state + queried surface/display capabilities.
- **Risks:**  
  - Complex extension/platform combinatorics increase regression risk.  
  - Several comments/TODOs indicate known gaps or conservative behavior (`IsSameNativeWindow` currently always true, UNASSIGNED VUIDs, limited layout-map robustness for multi-aspect).  
  - Heavy reliance on dynamic capability queries during validation can produce behavior differences if driver responses are inconsistent over time.
- **Study notes:** Follow lifecycle order for comprehension: create swapchain -> acquire -> present -> optional timing/present-id features -> retire/destroy. For issue triage, correlate failing VUID with the exact helper branch and feature gate.

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_ycbcr.cpp`
- **Purpose:** Validates sampler YCbCr conversion creation against format rules, features, and external-format behavior.
- **Important symbols/configuration:**  
  - `FormatRequiresYcbcrConversionExplicitly`: wraps format-table requirement with feature override (`formatRgba10x6WithoutYCbCrSampler`).  
  - `PreCallValidateCreateSamplerYcbcrConversion` (+ KHR alias): checks `format`, external AHB format chain, and required `VkFormatFeatureFlags2` bits for chroma offsets, reconstruction, and filtering.
- **Dependencies:** `core_validation.h`, Vulkan format utils (`vkuFormatRequiresYcbcrConversion`, `vkuFormatIsUNORM`, chroma-subsampled helpers), image utils, device external-format map (`ahb_ext_formats_map`), logging/location infra.
- **Integration role:** Acts as stateful complement to stateless checks where feature support depends on queried/tracked runtime format capabilities (especially external Android formats).
- **Risks:**  
  - External format handling depends on cached `ahb_ext_formats_map`; missing/stale entries can affect diagnostics quality.  
  - Correctness is sensitive to nuanced format-feature bit interpretation and spec evolution.
- **Study notes:** If debugging YCbCr creation failures, first classify path as external-format (`VK_FORMAT_UNDEFINED` + non-zero externalFormat) vs regular UNORM path, then inspect required feature bits for the chosen chroma/filter settings.

