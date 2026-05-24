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
