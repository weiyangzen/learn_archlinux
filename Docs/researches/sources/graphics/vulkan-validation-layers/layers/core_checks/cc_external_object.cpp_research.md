# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_external_object.cpp

Source group: `group-022013-86962b75d4ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_drawdispatch.cpp`

**Purpose**
- Central pre-call validation for action commands: draw (`vkCmdDraw*`), dispatch (`vkCmdDispatch*`), ray tracing trace calls, and mesh-task draws.
- Enforces VUID-backed rules before execution by inspecting command buffer state, bound pipeline/shader objects, descriptors, dynamic state, attachments, queries, and feature/property limits.

**Important symbols / configuration**
- Core orchestration:
  - `ValidateActionState(...)` is the shared entry point for most action commands.
  - Command-specific pre-call validators (`PreCallValidateCmdDraw*`, `PreCallValidateCmdDispatch*`, `PreCallValidateCmdTraceRays*`, `PreCallValidateCmdDrawMeshTasks*`).
- Key specialized validators:
  - Indexed draw/state: `ValidateGraphicsIndexedCmd`, `ValidateCmdDrawIndexedBufferSize`.
  - Shader-stage compatibility: `ValidateVTGShaderStages`, `ValidateMeshShaderStage`.
  - Descriptor paths: `ValidateActionStateDescriptorsPipeline`, `ValidateActionStateDescriptorsShaderObject`, descriptor heap/buffer checks.
  - Indirect command safety: `ValidateIndirectCmd`, `ValidateIndirectCountCmd`, `ValidateIndirectBufferDeviceAddress`, `ValidateIndirectCountBufferDeviceAddress`.
  - Rendering/pipeline correctness: color blend, sample locations, depth/stencil read-only checks, tessellation mode matching, vertex binding alignment/use, custom resolve, tile shading.
- Heavy use of feature/extension/property gates:
  - Examples: `maintenance6`, `robustBufferAccess2`, `multiDraw`, `multiDrawIndirect`, `drawIndirectCount`, `shaderObject`, `transformFeedback`, `primitiveFragmentShadingRate`, QCOM tile features, mesh shader properties, ray tracing properties.

**Dependencies**
- State tracker types: `CommandBuffer`, `Pipeline`, `ShaderObject`, `Buffer`, `ImageView`, `QueryPool`, `RenderPass`, descriptor-set/layout objects.
- SPIR-V reflection data via shader/module state (`entrypoint`, execution modes, resource interface variables).
- Generated VUID/location helpers and extension helpers.
- Utility helpers for alignment/math/format/layout checks and log formatting.

**Integration role**
- Sits on the validation hot path for nearly every GPU action command.
- Bridges API-call-level validation with tracked runtime state (`LastBound`, dynamic state, active queries/attachments).
- Coordinates multiple validation domains (pipeline/shader binding, descriptor compatibility, feature limits, protected memory, extension-specific semantics).

**Risks / attention points**
- Very high complexity and breadth: easy to introduce VUID drift or inconsistent behavior across similar commands.
- Some explicitly deferred checks (`TODO` comments, e.g. indirect `firstInstance` content validation) indicate known coverage gaps.
- Performance-sensitive path: descriptor/shader reflection checks can be expensive; caching (`NeedDrawStateValidated`) reduces cost but correctness depends on precise change tracking.
- Mixed pipeline vs shader-object paths create dual logic branches that can diverge over time.
- Several extension-specific edge cases (custom resolve, descriptor heap embedded samplers, external format resolve) are subtle and likely regression-prone.

**Study notes**
- Best entry point: read `ValidateActionState` first, then follow per-bind-point branches.
- Next, trace one full command family end-to-end (e.g. `vkCmdDrawIndexed*`) to understand shared vs command-specific checks.
- For descriptor logic, map the three modes explicitly: classic sets, descriptor buffer mode, descriptor heap mode.
- Keep a checklist of extension gates and corresponding VUIDs while reviewing to catch branch-specific omissions.

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_external_object.cpp`

**Purpose**
- Validates external object import/export semantics for memory, semaphores, and fences across platform handle types (FD, Win32, Fuchsia Zircon, Metal).
- Ensures handle-type compatibility, payload/lifetime constraints, and required create-time export/import metadata.

**Important symbols / configuration**
- Capability checks:
  - `CanSemaphoreExportFromImported(...)`
  - `CanFenceExportFromImported(...)`
  - These query physical-device external properties to validate export-from-import legality.
- FD path:
  - `PreCallValidateGetMemoryFdKHR`, `PreCallValidateImportSemaphoreFdKHR`, `PreCallValidateGetSemaphoreFdKHR`,
    `PreCallValidateImportFenceFdKHR`, `PreCallValidateGetFenceFdKHR`.
- Win32 path (`#ifdef VK_USE_PLATFORM_WIN32_KHR`):
  - Parallel validation for memory/semaphore/fence import/export.
- Fuchsia path (`#ifdef VK_USE_PLATFORM_FUCHSIA`):
  - Import semaphore validation plus post-call state recording for import/export transitions.
- Metal path (`#ifdef VK_USE_PLATFORM_METAL_EXT`):
  - `PreCallValidateExportMetalObjectsEXT` checks pNext export object chains and object eligibility.
  - `ValidateAllocateMemoryMetal` enforces dedicated-allocation and handle-type/importability rules.
  - Metal handle retrieval/property validators enforce allowed handle enums and creation-time flags.
- Helper:
  - `ValidateImportFence(...)` centralizes “fence not in-flight” checks before import.

**Dependencies**
- State tracker for memory, semaphore, fence, image/image view/buffer view/event objects.
- Dispatch helpers for querying external semaphore/fence/image format properties.
- `vku::FindStructInPNextChain` and pNext chain inspection utilities.
- Enum/string helpers for detailed diagnostics.

**Integration role**
- Acts as the core-validation gate for Vulkan external resource interop correctness.
- Couples runtime object state (imported type, pending signal state, in-use status) with spec-required handle capabilities and creation metadata.
- Platform blocks isolate OS/API-specific semantics while keeping shared rules in common helpers.

**Risks / attention points**
- Platform-conditional code paths can receive uneven test coverage and drift independently.
- Strong dependence on accurate tracked state (e.g., imported handle type, semaphore pending signal dependencies).
- Complex Metal `pNext` chain validation is error-prone due to many mutually exclusive/required combinations.
- Some validations reference ongoing spec issue discussions, implying evolving behavior boundaries.

**Study notes**
- Read by platform block (FD → Win32 → Fuchsia → Metal), then compare shared invariants (export-handle compatibility, imported-payload constraints).
- For semaphores/fences, focus on binary vs timeline semantics and temporary import rules.
- For Metal, map each export structure type to its required creation-time `VkExportMetalObjectCreateInfoEXT` flag and dedicated-allocation expectations.

