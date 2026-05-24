# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_shader_interface.cpp

Source group: `group-022017-dd05254f7b20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_shader_interface.cpp`

**Purpose**
- Implements cross-interface validation for graphics shader stages in `CoreChecks`, including vertex input vs shader inputs, stage-to-stage IO matching, fragment outputs vs attachments (render pass and dynamic rendering), tessellation stage coherence, and selected builtin/topology limits.

**Important symbols / configuration**
- `ValidateGraphicsPipelineShaderState(...)`: orchestrator for per-stage + cross-stage checks during pipeline creation.
- `ValidateInterfaceVertexInput(...)`: maps `VkPipelineVertexInputStateCreateInfo` locations to SPIR-V input interface slots; validates presence/type/bit-width/location usage and feature-gated behavior (`vertexAttributeRobustness`, `maintenance9`, `maintenance4`).
- `ValidateInterfaceBetweenStages(...)`: core producer/consumer slot matching by `(Location, Component)`; checks type/width, vector-size rule (maintenance4), mesh `PerPrimitiveEXT` matching, missing outputs/inputs, and builtin block matching.
- `ValidateFsOutputsAgainstRenderPass(...)` and `ValidateDrawDynamicRenderingFsOutputs(...)`: compare fragment outputs to color attachments and format numeric types; report undefined-value paths when writes are missing/mismatched/unused.
- `ValidatePipelineTessellationStages(...)`: validates tessellation subdivision/patch-size presence, consistency, and device-limit bounds.
- Uses many VUID-specific `LogError`/`LogPerformanceWarning`/`LogUndefinedValue` calls, tightly tied to spec compliance.
- Early exits for performance and mode gating:
  - `global_settings.only_report_errors` skips warning-class passes.
  - Dynamic state toggles skip some static checks.
  - Rasterization-disabled path skips FS attachment checks.

**Dependencies**
- SPIR-V state model: `spirv::Module`, `spirv::EntryPoint`, `StageInterfaceVariable`, execution modes, numeric/type helpers.
- Pipeline/render state trackers: `vvl::Pipeline`, render pass state, command buffer state, `LastBound`.
- Vulkan format/type helpers: `GetVertexInputFormatSize`, `vkuFormatIs64bit`, `vkuFormatComponentCount`, `spirv::GetFormatNumericType`.
- Device feature/property gates from `CoreChecks` (`enabled_features`, `phys_dev_props`).

**Integration role**
- Sits in core graphics validation path:
  - Pipeline creation-time validation (`ValidateGraphicsPipelineShaderState`).
  - Draw-time validation for dynamic rendering-specific attachment mapping and undefined output behavior.
- Bridges static SPIR-V interface metadata with runtime pipeline/rendering attachment state.

**Risks / limitations**
- Explicit TODO/workaround areas:
  - Nested struct interface handling returns early in stage-interface validation.
  - Struct numeric type unknown path skipped (`issue #12281`).
  - Array fragment outputs currently short-circuited (`issue #7923`).
  - BuiltIn block semantics noted as potentially underspecified in spec comments.
- Some checks intentionally warning/undefined-value only; may be suppressed by error-only mode and hide performance/debug signal.
- Complex location/component remapping in dynamic rendering increases edge-case risk.

**Study notes**
- The file’s core pattern is “build location/component maps, then reconcile producer/consumer pairs under feature gates.”
- Dynamic rendering validation is deferred to draw-time to account for runtime attachment mapping (including unused attachment extension behavior).
- Useful entry points for tracing behavior:
  - `ValidateGraphicsPipelineShaderState` (pipeline path)
  - `ValidateDrawDynamicRenderingFsOutputs` (runtime attachment path)
  - `ValidateInterfaceBetweenStages` (most central IO compatibility logic)

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_shader_object.cpp`

**Purpose**
- Implements `VK_EXT_shader_object` validation in `CoreChecks`: shader creation/linking constraints, per-command binding rules, draw-time shader-object compatibility, and mesh/task/vertex exclusivity logic.

**Important symbols / configuration**
- Stage-order utilities:
  - `graphics_stages`, `mesh_stages`, `FindNextStage(...)` for link-chain semantics.
- Creation-time checks:
  - `ValidateCreateShadersLinking(...)`: validates `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT` chains, stage mixing constraints, codeType consistency (SPIR-V vs binary), and feature-gated stages.
  - `ValidateCreateShadersSpirv(...)`: specialization validation, stateless SPIR-V checks, `spirv-val`, stage-level checks via `ValidateShaderStage`, tessellation-mode coherence across linked TESC/TESE, descriptor-heap embedded sampler rules.
  - `ValidateCreateShadersMesh(...)`: mesh+`DrawIndex` undefined-value rule unless `NO_TASK_SHADER` case bypass.
- API pre-call validators:
  - `PreCallValidateCreateShadersEXT`, `PreCallValidateDestroyShaderEXT`, `PreCallValidateCmdBindShadersEXT`, `PreCallValidateGetShaderBinaryDataEXT`.
- Draw-time shader-object validators:
  - `ValidateDrawShaderObject(...)` orchestrates:
    - dynamic-rendering-only requirement (no classic render pass),
    - stage adjacency via `nextStage`,
    - required bound-or-null stages,
    - independent-sets/layout-flag compatibility,
    - linked shader set completeness,
    - push constants / descriptor layout compatibility,
    - mesh/task/vertex and draw-command consistency.

**Dependencies**
- Shader object state and command binding state: `vvl::ShaderObject`, `LastBound`, `vvl::CommandBuffer`, descriptor set layouts/pipeline layouts.
- SPIR-V module/state and execution modes for shader-object SPIR-V paths.
- Draw-dispatch VUID mapping via `CreateActionVuid(...)` and `drawdispatch_vuids.h`.
- Device features/queue capabilities (`shaderObject`, tessellation/geometry/task/mesh features, supported queue flags).

**Integration role**
- Governs shader-object lifecycle and usage correctness across:
  - object creation (`vkCreateShadersEXT`),
  - binding (`vkCmdBindShadersEXT`),
  - draw/dispatch-time legality in dynamic rendering workflows.
- Reuses shared interface validation (`ValidateInterfaceBetweenStages`) to enforce cross-stage IO compatibility even without pipelines.

**Risks / limitations**
- Complexity from dual linking models (`nextStage` and explicit linked shader handles) can produce subtle binding-order failures.
- Validation assumes strict stage-null binding discipline; applications migrating from pipeline model may hit many hard errors.
- Some known spec/implementation nuance reflected in comments/TODOs (e.g., independent sets count/layout behaviors, mesh/task flag interactions).
- Error path density is high; incorrect feature enablement or queue selection causes cascaded failures.

**Study notes**
- Main mental model: shader objects replace monolithic graphics pipeline validation with staged checks distributed across create/bind/draw.
- Most critical draw-time invariants:
  1. Correct stage family (vertex path vs mesh path),
  2. `nextStage`/linked continuity,
  3. descriptor/push-constant compatibility across all bound graphics shader objects,
  4. dynamic-rendering-only usage.
- Useful trace anchors:
  - `ValidateCreateShadersLinking` (creation graph correctness),
  - `PreCallValidateCmdBindShadersEXT` (bind-time legality),
  - `ValidateDrawShaderObject*` suite (runtime composition correctness).

