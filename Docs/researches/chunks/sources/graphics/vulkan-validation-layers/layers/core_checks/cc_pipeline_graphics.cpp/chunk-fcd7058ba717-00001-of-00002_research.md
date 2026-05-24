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
