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
