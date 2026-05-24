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
