## `cc_copy_blit_resolve.cpp` (chunk `...00002-of-00002`)

### Purpose
This chunk implements Vulkan command pre-call validation for newer copy/resolve paths, especially device-address-based copy commands (`VK_KHR_copy_memory_indirect`, `VK_KHR_device_address_commands`) and resolve-mode constraints. It enforces spec VUIDs before command recording.

### Important symbols and checks
- `PreCallValidateCmdResolveImage2`  
  Calls `ValidateCmdResolveImage` plus `ValidateResolveImageModeInfo` to enforce depth/stencil resolve-mode capability, `independentResolve`, and `independentResolveNone` constraints.
- `ValidateStridedDeviceAddressRange`  
  Common validator for `VkStridedDeviceAddressRangeKHR`: `stride <= size`, valid device address range/usage, command-specific VUID switching.
- `ValidateCopyMemoryIndirectInfo` / `PreCallValidateCmdCopyMemoryIndirectKHR`  
  Validates flags, 4-byte alignment, stride multiple/sizeof bounds, `copyCount <= size/stride`, feature enablement, queue support, and protected-CB restriction.
- `ValidateCopyMemoryToImageIndirectInfo` / `PreCallValidateCmdCopyMemoryToImageIndirectKHR`  
  Adds image-side checks: memory bound, unprotected image requirement, transfer-dst usage, non-subsampled, sample count = 1, format feature bits (including indirect-copy dst feature), subresource/layer/mip bounds, layout validity, aspect/queue constraints.
- `ValidateCmdCopyMemoryToImage`  
  Shared validator for both `vkCmdCopyMemoryToImageKHR` and `vkCmdCopyImageToMemoryKHR` (direction toggled by function). Covers protected-memory rules, queue capability, granularity checks, address range usage/layout/overlap checks, subresource layout validation, and per-region device-address command/bounds checks.
- `PreCallValidateCmdCopyMemoryKHR`  
  Validates source/destination device-memory ranges, protected flags policy, and device-address command checks for memory-to-memory copies.

### Dependencies and integration role
- Uses core validation infrastructure: `CoreChecks`, `LogError`, `Location/Field`, `LogObjectList`, state fetch helpers (`GetRead`, `Get`), and many reusable validators (`ValidateDeviceAddressRange`, `ValidateSubresourceImageLayout`, `ValidateImageFormatFeatureFlags`, etc.).
- Pulls from device features/properties and queue capabilities: `enabled_features`, `phys_dev_ext_props`, `phys_dev_props_core11/core12`, command pool queue flags.
- Integrates as pre-call guards for Vulkan command entrypoints (`PreCallValidate...`) to block invalid command recording early.

### Risks / edge cases visible in this chunk
- TODO markers indicate incomplete coverage:
  - Maintenance9 depth-transition handling in indirect memory-to-image path.
  - 3D image layer rules issue placeholder (`#11332`).
- Potential maintenance risk from duplicated logic (`ValidateCmdCopyMemoryToImage` comment notes intentional duplication instead of further templating complexity).
- Heavy dependence on correct VUID selection by command/direction; regressions here can cause spec-mismatch diagnostics.

### Study notes
- This chunk is a good map of how Vulkan validation layers encode spec language into composable helper checks.
- The pattern is consistent: command-level feature/queue/protection gating first, then per-region structural/address/layout checks, then overlap and bounds checks.
- For onboarding, trace one command end-to-end:
  `PreCallValidate*` -> common validator -> helper validators -> `LogError(VUID, ...)` emissions.
