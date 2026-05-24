# Research: sources/graphics/vulkan-validation-layers/tests/unit/shader_object.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/tests/unit/shader_object.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/shader_object.cpp/chunk-b35e17bcc066-00001-of-00002_research.md` |
| 2 | 262144-358172 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/shader_object.cpp/chunk-b35e17bcc066-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b35e17bcc066-00001-of-00002`

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_object.cpp` (Chunk `00001/00002`)

### Purpose
This chunk is a large **negative test suite** for Vulkan `VK_EXT_shader_object` validation behavior.  
It intentionally issues invalid shader creation/bind/draw/dispatch sequences and verifies expected **VUID** errors via `m_errorMonitor`.

### Important symbols and configuration
- `class NegativeShaderObject : public ShaderObjectTest`
- Core test pattern:
  - `RETURN_IF_SKIP(Init...())` for capability-gated setup
  - Build shader code via `GLSLToSPV(...)` or `ASMtoSPV(...)`
  - Create/bind via `vk::CreateShadersEXT`, `vk::CmdBindShadersEXT`
  - Trigger validation and assert with `SetDesiredError(...)` + `VerifyFound()`
- Frequently used helpers:
  - `ShaderCreateInfo(...)`, `ShaderCreateInfoLink(...)`, `ShaderCreateInfoFlag(...)`
  - `CreateMinimalShaders()`, `InitDynamicRenderTarget()`, `SetDefaultDynamicStatesExclude(...)`
- Heavy extension/feature gating per test:
  - Examples: `VK_EXT_shader_object`, `VK_KHR_dynamic_rendering`, mesh/task, subgroup-size control, line rasterization, fragment shading rate, discard rectangles, sample locations, transform feedback, cooperative matrix, etc.

### Dependencies
- Test framework headers:
  - `layer_validation_tests.h`, `shader_object_helper.h`, `descriptor_helper.h`, `render_pass_helper.h`, `shader_helper.h`, `pipeline_helper.h`
- Vulkan wrappers/types used throughout:
  - `vkt::Shader`, `vkt::CommandBuffer`, `vkt::PipelineLayout`, `OneOffDescriptorSet`, `vkt::Image/View/Buffer`, `vku::InitStructHelper`
- Depends on generated Vulkan function pointers and shader templates (`shader_templates.h`).

### Integration role
This file is a primary guardrail for **shader-object validation-layer correctness**.  
It codifies spec compliance across:
- Shader create-time checks (code size, alignment, stage/nextStage legality, link rules, specialization constants)
- Runtime state checks (required dynamic state before draw/dispatch)
- Feature/extension interactions (mesh, tessellation, transform feedback, subgroup, multiview, etc.)
- SPIR-V semantic/runtime validation paths (capabilities, execution modes, limits)

### Risks and maintenance concerns
- **High churn risk**: hardcoded VUID strings will break when spec/layer IDs change.
- **Flaky coverage risk**: many tests depend on optional device features/extensions and can skip on some hardware/ICDs.
- **Large-file maintainability**: many repetitive patterns increase copy-paste/consistency risk.
- **Behavior coupling**: tests can be sensitive to framework defaults (`SetDefaultDynamicStatesExclude`) and mock ICD limitations.
- Chunk ends mid-test (`TessellationPatchSize`), so final context for later tests is not visible here.

### Study notes
- Best read by clusters, not linearly:
  1. Shader creation validity (`VkShaderCreateInfoEXT`, link rules, stage transitions)
  2. Bind-time constraints (`vkCmdBindShadersEXT`, queue family/cmd pool support)
  3. Draw-time dynamic state completeness (many `MissingCmdSet*` tests)
  4. Descriptor/push-constant compatibility between bound shaders
  5. SPIR-V runtime and limit validations (capabilities, execution modes, resource limits)
- The most reusable mental model: each test maps to one spec rule and one expected VUID; treat this file as a spec-to-test index for shader objects.

### Chunk 2: `chunk-b35e17bcc066-00002-of-00002`

### `sources/graphics/vulkan-validation-layers/tests/unit/shader_object.cpp` (chunk `b35e17...00002/00002`)

**Purpose**
- This chunk is the back half of `NegativeShaderObject` tests, focused on invalid shader-object usage and extension/feature-gated validation behavior.
- It asserts specific Vulkan VUIDs for `vkCreateShadersEXT`, `vkCmdBindShadersEXT`, `vkCmdDraw*`, `vkCmdDispatch*`, descriptor-heap flows, mesh/task shader flows, tessellation linkage rules, and independent-sets semantics.

**Important symbols and configuration**
- Core pattern: `TEST_F(NegativeShaderObject, <CaseName>)` + `m_errorMonitor->SetDesiredError("<VUID>")` + invalid command sequence + `VerifyFound()`.
- Reused helpers/types:
  - `InitBasicShaderObject`, `InitBasicMeshShaderObject`, `InitDynamicRenderTarget`, `CreateMinimalShaders`, `SetDefaultDynamicStatesExclude`.
  - `ShaderCreateInfo`, `ShaderCreateInfoLink`, `ShaderCreateInfoNoNextStage`, `GLSLToSPV`, `ASMtoSPV`.
  - `vkt::Shader`, `OneOffDescriptorSet`, `vkt::PipelineLayout`, `vkt::Buffer`, `vkt::Image`, `vkt::ImageView`.
- Feature/extension/API gating appears heavily:
  - `VK_EXT_shader_object`, `VK_EXT_descriptor_heap`, `VK_EXT_mesh_shader`, `VK_KHR_maintenance11`, `VK_EXT_custom_resolve`, `VK_EXT_line_rasterization`, etc.
  - API target switches (`SetTargetApiVersion(VK_API_VERSION_1_2/1_3)`).
- Notable disabled case: `DISABLED_VertexStride` references spec/VU rework.

**Dependencies**
- Depends on Vulkan validation test harness (`m_device`, command buffer wrappers, error monitor).
- Depends on SPIR-V assembly and GLSL compilation utilities.
- Uses physical-device property queries for limit/alignment-sensitive negative tests (`DescriptorHeapPropertiesEXT`, mesh shader limits, blend advanced props).

**Integration role**
- Provides conformance-style negative coverage for shader-object validation rules, especially cross-stage linkage and descriptor model transitions (set layouts vs descriptor heap mappings).
- Acts as regression guard for VUID mapping in core validation and extension-specific checks.

**Risks / fragility**
- High brittleness to spec/VUID churn (hard-coded VUID strings).
- Limit/alignment tests are vendor/property sensitive; some paths skip conditionally and may reduce coverage on some hardware.
- Several tests rely on subtle dynamic rendering + shader stage binding states; minor harness behavior changes can cause false failures.
- Descriptor-heap tests are complex and can mask root-cause if multiple invalid conditions coexist.

**Study notes**
- Strong thematic clusters in this chunk:
  1. Draw/dispatch stage binding validity (`nextStage`, null/unbound compute, mesh/task requirements).
  2. Descriptor interface validation (stage mismatch, type/count mismatch, missing layouts, independent sets).
  3. Descriptor heap model validation (creation flags, mapping alignment/source, heap bind requirements, reserved ranges).
  4. Tessellation linkage execution-mode compatibility (orientation/spacing VUIDs).
- For future maintenance, review spec sections tied to VUID families:
  - `1074x/0868x/0869x` (draw-stage/shader object binding),
  - `10383–10386` (shader resource interface),
  - `1129x–1137x` (descriptor heap + mapping/binding),
  - `1335x–1336x` (maintenance11 independent sets).
