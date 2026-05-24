# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_cmd_buffer_dynamic.cpp

Source group: `group-022010-3f1148fb4515`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_cmd_buffer_dynamic.cpp`

- **Purpose**: Central draw-time and pre-call validation for Vulkan dynamic state in `CoreChecks`; verifies required `vkCmdSet*` state was set, values are legal for current features/extensions/pipeline/shaders, and command usage matches spec VUIDs.
- **Important symbols/configuration**:
  - `ValidateDynamicStateIsSet()` maps `CBDynamicState` to `vvl::ActionVUID` and emits missing-state errors.
  - `GetDrawTimeDynamicStatus()` builds effective “state set” mask from command buffer + pipeline dynamic/ignored masks.
  - Draw path validators: `ValidateGraphicsDynamicStateSetStatus()`, `ValidateDrawDynamicState*()` (pipeline, vertex, fragment, value, render-pass, viewport/scissor).
  - Dynamic rendering checks: `ValidateDrawRenderingAttachmentLocation()` and `ValidateDrawRenderingInputAttachmentIndex()`.
  - Ray tracing dynamic-state check: `ValidateTraceRaysDynamicStateSetStatus()`.
  - Many `PreCallValidateCmdSet*` methods gate feature bits, extension enablement, limits, and parameter constraints before recording.
- **Dependencies**:
  - State tracker objects: `vvl::CommandBuffer`, `vvl::Pipeline`, `vvl::RenderPass`, shader states/SPIR-V metadata, attachment state.
  - Feature/extension/property sets: `enabled_features`, `extensions`, `phys_dev_props`, `phys_dev_ext_props`.
  - Helper layers: `dynamic_state_helper`, VUID tables (`drawdispatch_vuids.h`), logging, format/topology/math utilities.
- **Integration role**: High-traffic validation core for graphics/ray tracing command streams; ties together command buffer state tracking and spec-rule enforcement, and feeds detailed VUID-targeted diagnostics.
- **Risks**:
  - Very large, branching logic with many feature/extension combinations is regression-prone.
  - Manual switch/VUID mapping can drift from spec updates.
  - Shader-object vs pipeline paths differ; subtle parity gaps possible.
  - Several TODO comments indicate known spec-clarification or behavior alignment gaps.
- **Study notes**:
  - Best entry path: `ValidateDrawDynamicState()` -> `...SetStatus()` -> `...Pipeline/Vertex/Fragment/Value()`.
  - Track how `IsDynamic(...)`, `dynamic_state_status`, and `dynamic_state_value` interact; most errors are “set-status first, value validity second.”
  - Compare pre-call feature gates (`PreCallValidateCmdSet*`) with draw-time checks to understand two-phase validation design.

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_data_graph.cpp`

- **Purpose**: Validation for ARM Data Graph pipeline/session APIs (`vkCreateDataGraphPipelinesARM`, session creation, dispatch, property/memory requirement queries).
- **Important symbols/configuration**:
  - Creation checks: `ValidateDataGraphPipelineCreateInfo()`, `ValidateDataGraphPipelineShaderModuleCreateInfo()`.
  - Tensor sparsity rules: `ValidateTensorSemiStructuredSparsityInfo()` validates pNext chain, dimensions, group-size divisibility, uniqueness.
  - Main entry: `PreCallValidateCreateDataGraphPipelinesARM()` enforces exactly one datagraph-definition struct in `pNext`, required flags/resourceInfo rules, and shader module path constraints.
  - Session/runtime checks: `PreCallValidateCreateDataGraphPipelineSessionARM()`, `PreCallValidateCmdDispatchDataGraphARM()`, memory requirement validation, object-in-use destruction guard.
  - Post-call state capture: `PostCallRecordGetDataGraphPipelineSessionBindPointRequirementsARM()` stores bind-point requirements into session state.
- **Dependencies**:
  - Data graph state classes: `vvl::Pipeline`, `vvl::DataGraphPipelineSession`, descriptor/pipeline layout state.
  - Shared validators/logging: queue-support validation, shader module validation, pNext parsing (`vku::FindStructInPNextChain`), memory validity checks.
  - Feature toggles: `dataGraphShaderModule`, `dataGraphSpecializationConstants`, `dataGraphUpdateAfterBind`, `protectedMemory`.
- **Integration role**: New feature-area validation module that plugs into core pre-call/post-call flow and state tracking, especially around ARM datagraph pipeline lifecycle and dispatch safety.
- **Risks**:
  - Feature is evolving; TODO placeholders for identifier/QCOM model validation show incomplete coverage.
  - Heavy pNext-structure combinatorics can create edge-case gaps.
  - Dispatch correctness depends on session bind-point bookkeeping; stale or partial state capture would degrade checks.
- **Study notes**:
  - Start at `PreCallValidateCreateDataGraphPipelinesARM()` to see top-level contract.
  - Then trace session flow: create session -> query bind-point reqs (post-call record) -> memory requirement checks -> dispatch checks.
  - Pay attention to VUID split between structural (`pNext`/counts/flags) and runtime (`bound memory`, `bound pipeline match`) rules.

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_device.cpp`

- **Purpose**: Device/queue-family/device-mask/core object-lifetime validation and selected device-scoped API checks; also handles shader validation cache setup/persistence.
- **Important symbols/configuration**:
  - Queue-family validation helpers: `ValidateDeviceQueueFamily()`, `ValidatePhysicalDeviceQueueFamilies()`, `core::Instance::ValidateQueueFamilyIndex()`, `ValidateDeviceQueueCreateInfos()`.
  - Device creation: `PreCallValidateCreateDevice()` with maintenance9 queue-count exception and queue create constraints.
  - Device mask checks for command buffers/render passes: `ValidateDeviceMaskTo*()` and `PreCallValidateCmdSetDeviceMask*()`.
  - Object usage/lifetime: `ValidateObjectNotInUse()`, command pool destroy/reset in-use checks.
  - Queue retrieval checks: `PreCallValidateGetDeviceQueue*()`.
  - Device capability routing: `ValidateDeviceQueueSupport()` maps API function to required queue flags/VUID.
  - Validation cache lifecycle: `FinishDeviceSetup()` reads cache file + initializes `ValidationCache`; `PreCallRecordDestroyDevice()` writes cache and destroys cache object.
- **Dependencies**:
  - Core state: `device_state`, `physical_device_state`, queue properties, command pools/buffers/images/pipelines.
  - Dispatch calls for physical-device queries and format/image property checks.
  - SPIR-V tools + validator option plumbing for shader validation cache.
- **Integration role**: Foundational guardrails for almost all device-level operations; ensures early rejection of invalid queue/feature/lifetime usage and supports cross-run shader validation performance via cache.
- **Risks**:
  - `ValidateDeviceQueueSupport()` uses a function switch with `assert(false)` default; missing new API cases can silently skip until debug assert.
  - Cache file I/O/memory handling path is nontrivial and can fail in constrained environments.
  - Queue create validation has many interdependent rules (flags, priorities, totals), so spec updates can easily introduce drift.
- **Study notes**:
  - Read in order: queue family helpers -> `ValidateDeviceQueueCreateInfos()` -> `PreCallValidateCreateDevice()`.
  - For synchronization/lifetime behavior, focus on `ValidateObjectNotInUse()` plus command pool destroy/reset checks.
  - For device-group behavior, track all callers of `ValidateDeviceMaskTo*()` and their VUID mappings.

