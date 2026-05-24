# Research: sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_indirect_buffer_positive.cpp

Source group: `group-022131-d7ca27bed755`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_index_buffer_positive.cpp`
- **Purpose:** Positive GPU-AV coverage for indexed draw paths; ensures legal/allowed patterns do not trigger false OOB vertex/index/instance diagnostics.
- **Important symbols/config:** `PositiveGpuAVIndexBuffer : GpuAVTest`; heavy use of `CreatePipelineHelper`, `vkt::IndexBuffer`, `vkt::VertexBuffer`, `vkt::IndirectBuffer`, `vk::CmdDrawIndexed*`, `vk::CmdSetVertexInputEXT`, `vk::CmdBindVertexBuffers2EXT`.
- **Key feature/extension gates:** `VK_KHR_get_physical_device_properties2`, `VK_EXT_extended_dynamic_state{,2,3}`, `VK_EXT_vertex_input_dynamic_state`, `VK_EXT_vertex_attribute_divisor`, `VK_EXT_multi_draw`, `VK_EXT_robustness2`; features like `robustBufferAccess`, `vertexInputDynamicState`, divisors, dynamic states.
- **Dependencies:** test framework wrappers (`layer_validation_tests.h`, `pipeline_helper.h`, `buffer_helper.h`) plus queue/command abstractions and `m_errorMonitor`.
- **Integration role:** Regression guard for GPU-AV’s index/vertex fetch instrumentation across direct, indirect, multi-draw, dynamic vertex input, and instance-divisor semantics.
- **Risks/notes:** Several tests intentionally bind “risky” offsets/data but rely on shader-input usage/robustness rules to remain valid; behavior is sensitive to feature toggles and exact shader interface usage.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_indirect_buffer.cpp`
- **Purpose:** Negative GPU-AV suite for indirect draw/dispatch validation; verifies correct VUID/warning emission for invalid indirect parameters and limit violations.
- **Important symbols/config:** `NegativeGpuAVIndirectBuffer : GpuAVTest`; `LoadDeviceProfileLayer` + `fpvkSetPhysicalDeviceLimitsEXT` to force limits (notably `maxDrawIndirectCount` and compute workgroup limits); explicit `SetDesiredError*` / regex checks.
- **Coverage areas:** `vkCmdDrawIndirectCount*`, `vkCmdDrawIndexedIndirectCount*`, device-address commands (`CmdDrawIndirectCount2KHR`), mesh indirect count commands, first-instance legality (including divisor/dynamic vertex input/shader object paths), and `vkCmdDispatchIndirect`.
- **Dependencies:** `shader_templates.h` (mesh/fragment/compute shader snippets), mesh shader extension paths, dynamic rendering/shader object support, maintenance5 `VkBufferUsageFlags2CreateInfo`.
- **Integration role:** Core conformance-style GPU-AV failure matrix ensuring instrumentation catches command-buffer-resident bad data, not just API-time static checks.
- **Risks/notes:** Some tests are intentionally disabled due known driver-crash risk (`DISABLED_MeshTask`, linked issue comment); many cases are skip-prone if profile-layer or advanced features are unavailable.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_indirect_buffer_positive.cpp`
- **Purpose:** Positive complement for indirect-buffer GPU-AV logic; validates complex legal scenarios remain warning/error free.
- **Important symbols/config:** `PositiveGpuAVIndirectBuffer : GpuAVTest`; includes ray tracing setup via `vkt::rt::Pipeline`, mesh indirect draws, compute indirect with both classic pipeline and `VK_EXT_shader_object`.
- **Notable tests:** `BasicTraceRaysMultipleStages` (raygen/miss/closest-hit + TLAS), mesh indirect single/multi-command valid cases, `PipelineAndShaderObjectComputeDispatchIndirect` (issue regression), `RestoreStress` (state-restore stress across graphics/compute + shader objects), and maintenance5 buffer usage flags positive case.
- **Dependencies:** `ray_tracing_objects.h`, `shader_object_helper.h`, `shader_templates.h`, descriptor/pipeline helpers, dynamic rendering.
- **Integration role:** Prevents over-reporting regressions when GPU-AV tracks/restores pipeline state across mixed execution models and advanced extension stacks.
- **Risks/notes:** Highly feature-dense and cross-path; failures can reflect state-tracking regressions rather than single-command logic.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_mesh.cpp`
- **Purpose:** Negative GPU-AV mesh/task shader runtime validation, especially mesh output count and `taskPayloadSharedEXT` contract violations.
- **Important symbols/config:** `NegativeGpuAVMesh : GpuAVMesh`; VUID focus includes `VUID-RuntimeSpirv-MeshEXT-07332` and `...-12380`; uses mesh/task GLSL (and one Slang path) plus descriptor-backed control data.
- **Dependencies:** mesh test base (`GpuAVMesh`), pipeline/descriptor/shader helpers, fragment minimal shader.
- **Integration role:** Ensures runtime SPIR-V mesh/task interface validation is enforced at draw execution, not just pipeline creation.
- **Risks/notes:** Multiple `DISABLED_` tests indicate known unstable or not-yet-safe enforcement paths (especially payload coupling and shader-object variants); coverage is intentionally conservative where execution could be unsafe.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_mesh_positive.cpp`
- **Purpose:** Positive mesh/task shader GPU-AV tests plus shared mesh init helper.
- **Important symbols/config:** Defines `GpuAVMesh::InitBasicMeshAndTask(bool safe_mode)` (API 1.3 + mesh/task feature bring-up); `PositiveGpuAVMesh` tests: `BasicMesh`, `MultipleSetMeshOutput`, `TaskPayloadSharedMissingNoTask`.
- **Dependencies:** same helper stack (`layer_validation_tests.h`, `pipeline_helper.h`, `descriptor_helper.h`), mesh/fragment shaders, descriptor-backed uniform control.
- **Integration role:** Baseline “known-good” mesh/task execution and branch-sensitive behavior (payload declared but not used on executed path) to avoid false positives.
- **Risks/notes:** Validation outcome is path-sensitive in shader control flow; this file is also infrastructural because its init helper is consumed by negative mesh tests.

