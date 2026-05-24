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
