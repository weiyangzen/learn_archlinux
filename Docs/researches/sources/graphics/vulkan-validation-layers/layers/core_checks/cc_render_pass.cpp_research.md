# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_render_pass.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_render_pass.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/cc_render_pass.cpp/chunk-a5e0b4be2b3c-00001-of-00002_research.md` |
| 2 | 262144-416855 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/cc_render_pass.cpp/chunk-a5e0b4be2b3c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a5e0b4be2b3c-00001-of-00002`

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_render_pass.cpp` (CHUNK `0-262144`, partial)

### Purpose
This chunk implements a large portion of Vulkan render-pass and dynamic-rendering validation in `CoreChecks`. It enforces spec VUIDs for:
- Render pass compatibility (pipeline/framebuffer/render pass object matching)
- `vkCmdBeginRenderPass*` / `vkCmdEndRenderPass*` correctness
- `vkCreateRenderPass*` structural and attachment usage validity
- Extension-specific rules (multiview, fragment shading rate, fragment density map, device group, external format resolve, maintenance/sync features, QCOM/ARM paths)
- Dynamic rendering attachment constraints (`VkRenderingInfo`, resolve/layout/feedback-loop rules)

### Important Symbols / Configuration
- Core validators:
  - `ValidateRenderPassCompatibility`, `ValidateSubpassCompatibility`, `ValidateDependencyCompatibility`
  - `ValidateCmdBeginRenderPass`, `ValidateCmdEndRenderPass`
  - `ValidateCreateRenderPass`, `ValidateRenderpassAttachmentUsage`, `ValidateRenderPassDAG`
  - `ValidateDepthStencilResolve`
  - Dynamic rendering path: `ValidateRenderingAttachmentInfo*`, `ValidateBeginRendering*`
- Helpers:
  - `vvl::GetQuotientCeil` (ceil divide with denominator clamp)
  - `FormatSpecificLoadAndStoreOpSettings`
  - `ValidateAttachmentIndex`, `AddAttachmentUse`, `ValidateAttachmentReference`
- State/config drivers:
  - `enabled_features.*` (e.g., `multiview`, `synchronization2`, `dynamicRenderingLocalRead`, `multisampledRenderToSingleSampled`)
  - `phys_dev_props_*` and `phys_dev_ext_props.*` capability/property limits
  - `device_state` maps/properties for Android external format resolve and device-group counts
- Error plumbing:
  - Heavy `LogError(VUID, ...)` usage with `Location` and generated VUID mapping (`GetRenderPassCompatibilityVUID`)

### Dependencies
- Vulkan core + helper libs: enum/string helpers, format utils, pNext-chain scanners (`FindStructInPNextChain`)
- Validation layer state trackers:
  - `render_pass_state.h`, `cmd_buffer_state.h`, `image_state.h`, `buffer_state.h`
- Utility modules:
  - layout/format math helpers, image helpers, location/error formatting

### Integration Role
This file is a central enforcement point in the Core Validation layer between API entrypoints and state tracking:
- `PreCallValidate*` entry hooks call these routines before driver dispatch.
- It cross-checks command buffer state, render pass definitions, framebuffer/image view metadata, and physical-device capability bits.
- It bridges legacy render pass APIs and render-pass2 / dynamic rendering extension paths in one place.

### Risks / Observations
- High complexity and feature-flag branching increases regression risk when spec/extensions evolve.
- Chunk shows at least one suspicious comparison likely bug:
  - In `ValidateDepthStencilResolve`, depth numerical type check compares `ds_attachment_format` to itself (`vkuFormatDepthNumericalType(ds_attachment_format)` on both sides), which likely should compare DS vs resolve formats.
- Another minor code smell:
  - `vector_to_string` iterates with `used_as_fragment_shading_rate_attachment.size()` instead of the lambda arg size; safe in current call pattern but brittle.
- Signed/unsigned and extent arithmetic are carefully upcast in many places, but this area remains error-prone due to many bounds formulas.
- This is partial file view (chunk 1/2); last function is truncated mid-check, so full control flow and final validations are not visible yet.

### Study Notes
- Read this file as layered validators:
  1. Structural compatibility (`RenderPassCompatibility*`)
  2. Begin/end command-time checks
  3. Create-time graph/attachment legality
  4. Extension blocks (FSR/FDM/device-group/external-format/QCOM/ARM)
  5. Dynamic rendering-specific attachment validation
- Track VUID families by API path (`vkCreateRenderPass*`, `vkCmdBeginRenderPass*`, `vkCmdBeginRendering*`) to understand intent quickly.
- Keep a map of pNext structs handled here; many rules are activated only by specific pNext presence.

### Chunk 2: `chunk-a5e0b4be2b3c-00002-of-00002`

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_render_pass.cpp` (CHUNK `...00002-of-00002`)

### Purpose in this chunk
This portion implements **core validation for dynamic rendering and framebuffer compatibility**, with heavy focus on:
- `vkCmdBeginRendering*` attachment correctness
- suspend/resume rendering consistency
- `vkCmdEndRendering*` state closure checks
- framebuffer creation-time attachment and usage validation
- newer extension paths (fragment density map, fragment shading rate, tile shading, multisampled-render-to-single-sampled, external format resolve, local read mapping)

### Important symbols and configuration
Key entrypoints and helpers shown:
- `PreCallValidateCmdBeginRendering`, `PreCallValidateCmdBeginRenderingKHR`
- `ValidateBeginRendering*` family:
  - `...ColorAttachment`, `...DepthAttachment`, `...StencilAttachment`
  - `...DepthAndStencilAttachment`
  - `...MultisampledRenderToSingleSampled`
  - `...TileShadingCreateInfo`
  - `...Resume` + `ValidateSuspendResumeMismatch`
- `PreCallValidateCmdEndRendering`, `...EndRendering2KHR/EXT` + `ValidateCmdEndRendering`
- Render-pass state guards: `InsideRenderPass`, `OutsideRenderPass`, `ValidateCmdSubpassState`, `ValidateCmdNextSubpass`
- Framebuffer path:
  - `PreCallValidateCreateFramebuffer`
  - `ValidateFrameBufferAttachments`
  - `ValidateFrameBufferAttachmentsImageless`
  - `ValidateFrameBufferSubpasses`
  - `MatchUsage`
  - `MsRenderedToSingleSampledValidateFBAttachments`
  - `ValidateTileMemoryAttachments`
- Dynamic rendering local-read mapping:
  - `ValidateRenderingAttachmentLocations`, `PreCallValidateCmdSetRenderingAttachmentLocations*`
  - `ValidateRenderingInputAttachmentIndices`, `PreCallValidateCmdSetRenderingInputAttachmentIndices*`
- Format capability checker:
  - `ValidateCustomResolveCreateInfoEXT`

Feature/property gates used throughout:
- `enabled_features.*` (e.g. `nestedCommandBuffer`, `dynamicRenderingLocalRead`, `attachmentFragmentShadingRate`, `fragmentDensityMap`, `externalFormatResolve`, `maintenance7`)
- physical device limits/properties:
  - `maxColorAttachments`
  - `maxPerStageDescriptorInputAttachments`
  - `maxMultiviewViewCount`
  - fragment-density texel/layer constraints
  - independent depth/stencil resolve behavior

### Dependencies
Primary internal dependencies:
- state tracking types: `vvl::CommandBuffer`, `vvl::ImageView`, `vvl::Image`, `vvl::RenderPass`, framebuffer/memory state
- pNext parsing utility: `vku::FindStructInPNextChain<...>()`
- Vulkan format/feature helpers: `vkuFormatHasDepth`, `vkuFormatHasStencil`, `vkuFormatIsColor`, `GetPotentialFormatFeatures`, `GetPhysicalDeviceImageFormatProperties`
- error path infra: `LogError`, `Location`, `LogObjectList`, `FormatHandle`
- stringifiers: `string_Vk*` helpers for detailed diagnostics

### Integration role
This chunk is a **validation hub on API call boundaries**:
- Hooks are `PreCallValidate*` functions invoked before Vulkan commands.
- It combines static structure checks, feature/extension gating, and current runtime command buffer/render pass state.
- It enforces spec VUIDs and also includes some temporary `UNASSIGNED-*` checks where spec VUIDs are pending.

### Risks and maintenance concerns
- High branching complexity and extension cross-product make regression risk high.
- Some checks intentionally short-circuit with `else if`; only first mismatch reported per path, which may hide additional issues in one call.
- Repeated logic across color/depth/stencil and imageless/non-imageless framebuffer paths can drift over time.
- Multiple TODOs reference pending Khronos VUID/spec work, so behavior may need updates when spec finalizes.
- Validation depends on accurate cached properties/features and command-buffer substate history; stale state bugs would cascade into false positives/negatives.

### Study notes
- For dynamic rendering flow, follow: `PreCallValidateCmdBeginRendering` → `ValidateBeginRendering*` helpers.
- For suspend/resume behavior, focus on `ValidateSuspendResumeMismatch` + `CheckAttachmentInfoMismatch` (field-by-field compare including clear values).
- For framebuffer creation, compare normal vs imageless pipelines (`ValidateFrameBufferAttachments` vs `...Imageless`) and how `MatchUsage` is reused.
- For extension interactions, map each VUID cluster by extension:
  - fragment density map
  - fragment shading rate
  - external format resolve (Android)
  - QCOM tile shading/per-tile execution
  - multisampled-render-to-single-sampled
- This chunk appears to be the second half of the file, so earlier helper definitions and shared invariants are outside this view.
