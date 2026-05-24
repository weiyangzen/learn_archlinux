# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_pipeline_ray_tracing.cpp

Source group: `group-022015-e30422228f3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_image_layout.cpp`
- **Purpose:** Central image-layout validation and layout-state transition logic across descriptors, barriers, render passes, dynamic rendering, clears, video use, and host copy paths.
- **Important symbols/configuration:** `LayoutUseCheckAndMessage`, `ValidateDescriptorImageLayout`, `ValidateSubresourceImageLayout`, `ValidateVideoImageLayout`, `ValidateCmdBufImageLayouts`, `UpdateCmdBufImageLayouts`, `ValidateFramebufferAndRenderPassLayouts`, `ValidateImageBarrierLayouts`, `RecordTransitionImageLayout`, `ValidateHostCopyCurrentLayout`; feature gates like `disabled[image_layout_validation]`, `enabled_features.unifiedImageLayoutsVideo`, `enabled_features.synchronization2`.
- **Dependencies:** Heavy use of `vvl::Image`/`ImageView`/`CommandBuffer`/`RenderPass` state, `subresource_encoder`, `RangeGenerator`, `ForEachMatchingLayoutMapRange`, sparse container splice/overlay utilities, swapchain state, extension/feature/property tables.
- **Integration role:** Bridges command-buffer-local expected/current layout tracking with global image layout maps, then emits VUID-specific errors at command record time and submit-time consistency checks.
- **Risks:** High branch complexity for depth/stencil split layouts and aspect-specific checks; several `TODO` paths indicate known edge gaps (range handling, external images, VUID placeholders); per-subresource error loops can be noisy/perf-heavy.
- **Study notes:** Follow the lifecycle `TrackImageFirstLayout` -> `SetImageLayout/SetImageViewLayout` -> `ValidateCmdBufImageLayouts` -> `splice` to global map; understand `first_layout` vs `current_layout` semantics.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_pipeline.cpp`
- **Purpose:** Shared pipeline validation utilities used by create/bind/query APIs across graphics/compute/ray-tracing/data-graph paths.
- **Important symbols/configuration:** `ValidatePipelineRobustnessCreateInfo`, `ValidatePipelineExecutableInfo` (+ `PreCallValidateGetPipelineExecutable*`), `PreCallValidateCmdBindPipeline`, `ValidatePipelineBindPoint`, `ValidateSpecializations`, `ValidateShaderStageMaxResources`, `ValidatePipelineShaderStage`, `PreCallValidateGetPipelineKeyKHR`, `PreCallValidateReleaseCapturedPipelineDataKHR`.
- **Dependencies:** Pipeline/render-pass/command-buffer/pipeline-layout state, physical device limits/features/properties, queue-family capabilities, extension feature bits, and `DispatchGetPipelineExecutablePropertiesKHR`.
- **Integration role:** Common enforcement layer for many API entrypoints; maps API/function context to specific VUIDs and capability checks before state changes.
- **Risks:** Many feature-interaction branches (robustness/update-after-bind/protected access/subgroup flags) are regression-prone; runtime executable-count dispatch in validation may be costly; typo-like strings (e.g., “PropertiessKHR”) can reduce diagnostic quality.
- **Study notes:** Build a table of bind-point checks by `loc.function`; separate “feature enabled” vs “feature supported” logic in robustness validation.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_pipeline_compute.cpp`
- **Purpose:** Compute-pipeline-specific create-time validation.
- **Important symbols/configuration:** `PreCallValidateCreateComputePipelines`, `ValidateComputePipelineDerivatives`; checks shader stage validity, derivative base ordering/flags, robustness pNext, embedded samplers count, and pipeline-layout independent-sets misuse.
- **Dependencies:** `PipelineStates`, compute `vvl::Pipeline` stage data, chassis stateless SPIR-V module bookkeeping, shared core pipeline validators.
- **Integration role:** Called in `vkCreateComputePipelines` pre-call path; composes generic shader/pipeline checks with compute-only derivative/layout rules.
- **Risks:** Intentional optimization validates stateless pipeline pNext shader module only for first create-info entry, so per-entry pNext issues could be under-checked in multi-create batches.
- **Study notes:** Contrast derivative logic here with graphics/ray-tracing paths; note use of `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT` rejection for compute.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_pipeline_ray_tracing.cpp`
- **Purpose:** Ray-tracing pipeline validation for NV and KHR create flows, including shader groups and library linking constraints.
- **Important symbols/configuration:** `GroupHasValidIndex`, `ValidateRayTracingPipeline`, `PreCallValidateCreateRayTracingPipelinesNV`, `PreCallValidateCreateRayTracingPipelinesKHR`, `ValidateRayTracingPipelineLibrary`; checks group-stage typing, derivative base rules, recursion limits, cluster AS feature, library flag/interface compatibility.
- **Dependencies:** RT pipeline state (`shader_stages_ci`, library create info), physical device RT limits/properties, chassis stateless SPIR-V data, shared shader-stage validation helpers.
- **Integration role:** Main pre-call guardrails for RT pipeline creation and RT pipeline library composition correctness.
- **Risks:** Complex cross-library index and flag propagation logic is easy to break; mixed use of `VK_PIPELINE_CREATE_*` and `*_2` style flags increases subtle mismatch risk.
- **Study notes:** Track KHR vs NV deltas (VUIDs, recursion fields, deferred op path) and inspect `vuid_map` as the flag-inheritance contract for libraries.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_query.cpp`
- **Purpose:** End-to-end validation for query pool creation/destruction, query begin/end/reset, query result retrieval/copy, timestamps, performance queries, and video-query interactions.
- **Important symbols/configuration:** `ValidatePerformanceQueryResults`, `ValidateQueryPoolWasReset`, `ValidateBeginQuery`, `ValidateCmdEndQuery`, `ValidateQueryPoolIndex`, `ValidateQueriesNotActive`, `ValidateCmdWriteTimestamp`, `VerifyQueryIsReset`, `ValidatePerformanceQuery`, plus pre-call validators for copy/results/to-memory/reset/indexed variants.
- **Dependencies:** Query pool/cmd buffer/render pass/video session/buffer state, queue family properties/ext props, feature toggles (`hostQueryReset`, `occlusionQueryPrecise`, performance/video features), device-address validation helpers.
- **Integration role:** Core conformance enforcement for query state machine across host and command-buffer paths, coordinating local command recording state with global query pool state.
- **Risks:** Very large query-type switch and duplicated condition branches are maintenance-heavy; subtle indexed vs non-indexed VUID routing can regress; mixed local/global query state tracking is easy to mis-handle.
- **Study notes:** Model query behavior as a state machine (`UNKNOWN`/`RESET`/`AVAILABLE`) and map constraints by query type, queue capability, render-pass scope, and video/performance mode.

