# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_copy_blit_resolve.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_copy_blit_resolve.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/cc_copy_blit_resolve.cpp/chunk-5d6b480b4d68-00001-of-00002_research.md` |
| 2 | 262144-296980 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/cc_copy_blit_resolve.cpp/chunk-5d6b480b4d68-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5d6b480b4d68-00001-of-00002`

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_copy_blit_resolve.cpp` (chunk 1/2)

### Purpose
- Implements `CoreChecks` pre-call validation for Vulkan transfer commands: buffer copy, image copy, buffer↔image copy, host image copy, blit, and resolve.
- Encodes Vulkan spec Valid Usage checks (VUID-driven), especially region bounds, format/aspect compatibility, layouts, queue capabilities, feature/extension gating, and overlap safety.

### Important symbols and configuration paths
- Region/math helpers:
  - `ImageRegionIntersection`, `GetRegionIntersection`, `RegionIntersectsBlit`
  - `IsExtentEqual`, `IsExtentAllZeroes`, `IsExtentAllOne`, `IsExtentAligned`
- Transfer granularity:
  - `GetImageTransferGranularity`
  - `ValidateTransferGranularityOffset`, `ValidateTransferGranularityExtent`
- Aspect/format checks:
  - `IsValidAspectMaskForFormat`, `DescribeValidAspectMaskForFormat`
- Copy-region wrapper:
  - `ImageCopyRegion` centralizes normalized layer counts, subresource extents, and compressed/uncompressed adjusted extents.
- Main validators (templated to share logic across `*2`, `KHR`, host variants):
  - `ValidateCmdCopyBuffer`, `ValidateCmdCopyImage`, `ValidateCmdCopyImageToBuffer`, `ValidateCmdCopyBufferToImage`
  - `ValidateCmdBlitImage`, `ValidateCmdResolveImage`
  - Host-side: `ValidateMemoryImageCopyCommon`, `ValidateHostCopyImageCreateInfos`, `ValidateHostCopyImageLayout`, `UsageHostTransferCheck`
- Feature/extension/API branching heavily affects behavior:
  - `maintenance1`, `maintenance5`, `maintenance8`, `maintenance10`, `maintenance11`
  - `VK_KHR_maintenance1`, `VK_KHR_sampler_ycbcr_conversion`, `VK_EXT_separate_stencil_usage`
  - queue family flags (`GRAPHICS/COMPUTE/TRANSFER`) and format feature bits for depth/stencil copy on non-graphics queues.

### Dependencies
- Internal validation/state systems:
  - `core_validation.h`, `cc_vuid_maps.h`, `error_location.h`, `logging.h`
  - state tracker objects: `vvl::Image`, `vvl::Buffer`, `vvl::CommandBuffer`, `vvl::PhysicalDevice`
- Vulkan format/layout helpers:
  - `vk_format_utils.h`, `vk_enum_string_helper.h`
- Utility math/range helpers:
  - `utils/math_utils.h`, `utils/image_utils.h`, container/range intersection helpers.

### Integration role
- This file is a major transfer-validation hub in `CoreChecks`; public `PreCallValidate*` entry points route API calls into shared helpers.
- Works with state tracker for object metadata and with VUID mapping utilities to emit spec-accurate diagnostics.
- Bridges stateless-style region checks with stateful checks (memory binding, sparse/full binding, usage flags, protected memory, current layout).

### Risks and notable observations
- High branch complexity increases regression risk when new features/extensions are added.
- Multiple O(`regionCount^2`) overlap scans (`same image` copy/blit cases) can be costly for very large region arrays.
- Numeric path correctness is critical (compressed block math, offset/extents, 64-bit bounds); small mistakes produce false positives/negatives.
- In this chunk, `RegionIntersects` references `has_instersection` (spelling) while struct field is `has_intersection`; likely dead code or a typo in this snapshot, but worth confirming in full source.
- Chunk ends mid-function (`ValidateResolveImageModeInfo`), so full resolve-mode validation logic is not visible yet.

### Study notes
- Best reading order:
  1. `ImageCopyRegion` + extent/aspect helpers
  2. `ValidateHeterogeneousCopyData` and transfer-granularity checks
  3. `ValidateCmdCopyImage` (most complex decision matrix)
  4. host-copy validators (`ValidateMemoryImageCopyCommon`, `ValidateHostCopyImageCreateInfos`)
  5. `ValidateCmdBlitImage` and `ValidateCmdResolveImage`
- Build a test matrix by axis: image type (1D/2D/3D), compressed/multiplane/depth-stencil, queue family type, maintenance feature toggles, and `VK_REMAINING_ARRAY_LAYERS`.

### Chunk 2: `chunk-5d6b480b4d68-00002-of-00002`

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
