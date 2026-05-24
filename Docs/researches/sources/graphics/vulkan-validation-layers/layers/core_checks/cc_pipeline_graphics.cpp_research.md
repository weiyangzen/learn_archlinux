# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_pipeline_graphics.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_pipeline_graphics.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/cc_pipeline_graphics.cpp/chunk-fcd7058ba717-00001-of-00002_research.md` |
| 2 | 262144-310541 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/cc_pipeline_graphics.cpp/chunk-fcd7058ba717-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fcd7058ba717-00001-of-00002`

## [cc_pipeline_graphics.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/layers/core_checks/cc_pipeline_graphics.cpp) (chunk 1/2)

**Purpose**
- Central graphics-pipeline validation module in `CoreChecks`.
- Performs:
  - Create-time validation (`PreCallValidateCreateGraphicsPipelines`, `ValidateGraphicsPipeline*` family).
  - Link-time/library compatibility validation (GPL + `VkPipelineLibraryCreateInfoKHR`).
  - Draw-time compatibility checks between bound pipeline and active render pass/dynamic rendering (`ValidateDrawPipeline*`).

**Important symbols/configuration**
- Core state objects: `vvl::Pipeline`, `vvl::RenderPass`, `vvl::CommandBuffer`, `LastBound`.
- Validation switches:
  - `enabled_features.*` (feature gates),
  - `extensions.*` (extension gates),
  - `phys_dev_props` / `phys_dev_ext_props` (limits + capability properties),
  - `pipeline.IsDynamic(...)` (dynamic-state bypass paths).
- Heavy use of `vku::FindStructInPNextChain<>` for extension structs and cross-struct consistency.
- Error contract is VUID-driven via `LogError("VUID-...")`; this file is a major mapping point from spec rules to runtime diagnostics.

**Dependencies**
- State tracker and core validation subsystems (`state_tracker/*`, `core_validation.h`, `cc_state_tracker.h`).
- Vulkan helpers (`vk_enum_string_helper`, struct compare/math/image/action utils).
- Generated tables and dispatch (`generated/*`, `drawdispatch_vuids.h`).
- SPIR-V/stateless interaction in `PreCallValidateCreateGraphicsPipelines` (notably only first pipeline in batch gets pNext stateless SPIR-V checks for performance/simplicity).

**Integration role**
- Acts as the graphics-pipeline rule hub: combines object state tracking, feature/property capability checks, and spec VUID reporting.
- Bridges pipeline creation and later draw-time enforcement, especially for:
  - dynamic rendering vs legacy render pass,
  - graphics pipeline library linking,
  - dynamic-state legality,
  - format/sample/layout compatibility.

**Risks / edge cases**
- Complexity is very high; many branch paths depend on combinations of dynamic state, GPL ownership, and extension features.
- Chunk includes fragile cross-library layout/set-layout/push-constant comparisons; regressions likely if layout semantics evolve.
- Mixed render-pass models (legacy vs dynamic rendering) and custom resolve paths have many similar-but-not-identical checks.
- Partial optimization in batch create (only first pipeline’s stateless pNext SPIR-V check) is intentional but easy to misinterpret.

**Study notes**
- Read this file by validation phase:
  1. Create entrypoint (`PreCallValidateCreateGraphicsPipelines`),
  2. Per-state validators (`VertexInput`, `Rasterization`, `Multisample`, `ColorBlend`, etc.),
  3. GPL/linking block (`ValidateGraphicsPipelineLibrary`, `ValidatePipelineLibraryCreateInfo`),
  4. Draw-time validators (`ValidateDrawPipeline*`).
- Track “ignore because dynamic” patterns carefully; many VUIDs fire only when state is static.
- This chunk ends mid-function (`ValidateDrawPipelineDynamicRenderpassUnusedAttachments`), so final dynamic-rendering attachment checks continue in chunk 2.

### Chunk 2: `chunk-fcd7058ba717-00002-of-00002`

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
