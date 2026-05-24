## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_pipeline_graphics.cpp` (chunk `00002/00002`)

### Purpose
This chunk is the late-stage graphics pipeline validation path in `CoreChecks`, focused on draw-time compatibility between:
- bound graphics pipeline state,
- current render pass or dynamic rendering state,
- active attachments/framebuffer,
- enabled Vulkan features/properties/extensions.

It emits spec-linked errors via `LogError(CreateActionVuid(...))` and returns `skip` to block invalid usage.

### Important symbols and configuration
- Core entrypoints in this chunk:
  - `ValidateDrawPipelineDynamicRenderpass*` family:
    - format matching for color/depth/stencil attachments (including `dynamicRenderingUnusedAttachments` behavior),
    - fragment shading rate / fragment density map pipeline flag requirements,
    - legacy dithering flag consistency,
    - sample-count compatibility.
  - `ValidatePipelineVertexDivisors`
  - `ValidateGraphicsPipelineDerivatives`
  - `ValidateMultiViewShaders`
  - `ValidateMultiviewPerViewViewports`
  - `ValidateDrawPipelineFramebuffer`
  - `ValidateDrawPipelineFragmentDensityMapLayered`
  - `ValidateDrawPipelineRasterizationState`
  - `ValidatePipelineDiscardRectangleStateCreateInfo`
  - `ValidatePipelineAttachmentSampleCountInfo`
- Heavily feature-gated by `enabled_features.*` (examples: `dynamicRenderingUnusedAttachments`, `legacyDithering`, multiview feature bits, stippled line feature bits).
- Uses device limits/properties (`phys_dev_props`, `phys_dev_props_core14`, extension props like mesh/discard rectangle).

### Dependencies
- Validation-layer state types: `vvl::Pipeline`, `vvl::RenderPass`, `vvl::CommandBuffer`, `vvl::ImageView`.
- PNext parsing helpers: `vku::FindStructInPNextChain<...>()`.
- Utility/logging helpers: `CreateActionVuid`, `LogError`, `LogUndefinedValue`, `LogObjectList`, `FormatHandle`, `MostSignificantBit`, `CountSetBits`, `string_Vk*`.
- Relies on tracked command buffer runtime state:
  - `active_attachments`, `active_subpasses`, dynamic state values, inherited rendering info.

### Integration role
- Sits at the boundary of pipeline creation-time assumptions and draw-time actual state.
- Enforces cross-object consistency that cannot be fully checked at pipeline creation:
  - runtime attachment formats/sample counts,
  - dynamic rendering inheritance values,
  - framebuffer layering and shader built-ins (`gl_Layer`),
  - dynamic vs static state interactions.

### Risks / maintenance hotspots
- Dynamic-rendering branching is complex; behavior differs when `dynamicRenderingUnusedAttachments` is enabled.
- Many similar VUID checks for color/depth/stencil paths increase drift risk.
- `ValidateDrawPipelineRasterizationState` contains a `TODO` for dynamic rendering parity, suggesting incomplete mirrored checks.
- Multiview logic depends on MSB-of-mask semantics; off-by-one misunderstandings are easy.
- Mixed static/dynamic state paths (e.g., line rasterization/stipple, rasterization samples) are easy regression points.

### Study notes
- Trace one full validation flow from draw command to these helpers to see call ordering and short-circuit behavior.
- Map each helper to its Vulkan VUID cluster to understand intended spec coverage.
- Compare dynamic-rendering and legacy-renderpass branches side-by-side; this file contains several “same rule, different source of truth” patterns.
- Watch inheritance-specific paths (`use_dynamic_rendering_inherited`) for secondary command buffer edge cases.
