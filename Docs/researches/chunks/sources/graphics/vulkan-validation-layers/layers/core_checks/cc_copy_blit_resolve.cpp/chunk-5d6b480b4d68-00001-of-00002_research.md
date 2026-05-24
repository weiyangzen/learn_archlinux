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
