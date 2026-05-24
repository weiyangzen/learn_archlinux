# Research: sources/graphics/vulkan-validation-layers/tests/unit/dynamic_state.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/tests/unit/dynamic_state.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/dynamic_state.cpp/chunk-6a1a06e50ded-00001-of-00002_research.md` |
| 2 | 262144-291777 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/dynamic_state.cpp/chunk-6a1a06e50ded-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6a1a06e50ded-00001-of-00002`

## CHUNK Notes — `sources/graphics/vulkan-validation-layers/tests/unit/dynamic_state.cpp` (bytes 0–262144)

### Purpose
This chunk is a large **negative-test suite** for Vulkan dynamic state validation. It verifies that Validation Layers emit the correct **VUID-tagged errors** when dynamic states are missing, misconfigured, out-of-range, or used without required extensions/features.

### Important Symbols / Configuration
- `class NegativeDynamicState : public DynamicStateTest`
  - Local helpers:
    - `ExtendedDynamicStateDrawNotSet(...)`
    - `ExtendedDynamicState3PipelineFeatureDisabled(...)`
    - `InitLineRasterizationFeatureDisabled()`
- Core test harness patterns:
  - `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`, `SetTargetApiVersion(...)`
  - `RETURN_IF_SKIP(Init(...))`, `InitRenderTarget(...)`, `InitDynamicRenderTarget(...)`
  - `CreatePipelineHelper` for pipeline construction and dynamic-state injection
  - `m_errorMonitor->SetDesiredError("VUID-...")` + `VerifyFound()` for assertion
- Repeated focus on `vk::CmdDraw` failure paths when state wasn’t set after pipeline bind, or was invalidated by binding static pipelines.

### Dependencies
- External:
  - `gtest`
  - Vulkan headers (`vulkan_core.h`)
- Internal framework:
  - `layer_validation_tests.h`
  - `pipeline_helper.h`
  - `render_pass_helper.h`
  - test utility wrappers/types (`vkt::Buffer`, `vkt::Image`, `vkt::CommandBuffer`, `VkShaderObj`, `vku::InitStructHelper`, etc.)

### Integration Role
- Acts as a **regression safety net** for dynamic-state tracking in Validation Layers:
  - Core dynamic state (viewport/scissor/line width/depth bias/stencil/depth bounds)
  - `VK_EXT_extended_dynamic_state` / `_2` / `_3`
  - `VK_EXT_vertex_input_dynamic_state`
  - `VK_EXT_color_write_enable`
  - `VK_EXT_discard_rectangles`
  - `VK_EXT_sample_locations`
  - several NV/EXT specialty states (exclusive scissor, shading rate image, coverage reduction, provoking vertex, etc.)
- Validates both:
  - pipeline creation-time VUs
  - command recording / draw-time VUs
  - state invalidation behavior across pipeline switches and command buffer reset lifetimes.

### Risks / Fragility
- **High spec-coupling**: hardcoded VUID strings are brittle when spec/VUID mappings change.
- **Feature-matrix complexity**: many extension/feature combinations increase maintenance burden.
- **Monolithic file**: very large scope in one unit can make failures harder to localize and increase runtime.
- Some tests intentionally expect multiple errors and suppress unexpected ones; this can hide secondary regressions if not reviewed carefully.
- One disabled test appears (`DISABLED_SampleLocations`), indicating known unresolved behavior/spec issue linkage.

### Study Notes
- Best read by thematic groups:
  1. baseline dynamic-state-not-set draw failures
  2. extended dynamic state 1/2/3 enable/disable + duplicate checks
  3. state invalidation via static pipeline binds
  4. parameter-boundary tests (`CmdSet*` validation)
  5. sample-locations and multisample interactions
- Helper functions at class scope are key for reducing repetition and understanding intended invariant patterns.
- This chunk ends mid-test (`InterpolateAtSample`), so behavior in the tail of that test and later file content is not visible here.

### Chunk 2: `chunk-6a1a06e50ded-00002-of-00002`

## `sources/graphics/vulkan-validation-layers/tests/unit/dynamic_state.cpp` (chunk `6a1a06e50ded-00002-of-00002`)

### Purpose
This chunk is a **negative test suite segment** for Vulkan dynamic state validation.  
Each `TEST_F(NegativeDynamicState, ...)` sets up a pipeline/command sequence that intentionally violates dynamic-state rules, then asserts expected validation errors/warnings (mostly by VUID string).

### Important symbols and configuration
- **Test harness patterns**
  - `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`, `RETURN_IF_SKIP(Init())`: capability gating.
  - `CreatePipelineHelper pipe(*this)`: central pipeline setup; dynamic states added via `pipe.AddDynamicState(...)`.
  - `m_command_buffer.Begin*`, `vk::CmdBindPipeline`, `vk::CmdDraw`: command recording path under test.
  - `m_errorMonitor->SetDesiredError(...)` / `SetDesiredWarning(...)` + `VerifyFound()`: expected validation outcome.
- **State/config objects used heavily**
  - Dynamic rendering structs (`VkPipelineRenderingCreateInfo`, `VkRenderingInfo`, `VkRenderingAttachmentInfo`).
  - Feature-specific structs (e.g., `VkMultisampledRenderToSingleSampledInfoEXT`).
  - Render pass/subpass setup for multiview invalidation scenarios.

### Key test themes covered in this chunk
- Missing required dynamic state before draw:
  - color blend enable/equation/write mask/advanced, depth compare op, depth write enable, depth clamp range.
- Invalid dynamic state value combinations:
  - rasterization samples mismatches (dynamic rendering + resolve + MSRTSS),
  - rasterization stream with primitives-generated query,
  - line rasterization mode conflicts.
- API misuse/parameter validation:
  - zero `attachmentCount` for `vkCmdSetColorBlendEnableEXT` / `vkCmdSetColorWriteMaskEXT`,
  - null pointer in `vkCmdSetDepthClampRangeEXT`.
- State invalidation edge cases:
  - rebinding same pipeline warning path,
  - multiview + `vkCmdNextSubpass` invalidating dynamic state,
  - mesh/non-mesh pipeline transitions invalidating tied dynamic state.

### Dependencies
- Vulkan extensions/features (not exhaustive):  
  `VK_EXT_extended_dynamic_state`, `..._2`, `..._3`, `VK_KHR_dynamic_rendering`, `VK_EXT_multisampled_render_to_single_sampled`, `VK_EXT_transform_feedback`, `VK_EXT_primitives_generated_query`, `VK_EXT_depth_clamp_control`, `VK_EXT_line_rasterization`, `VK_EXT_mesh_shader`.
- Test framework/utilities:
  - `vkt::*` wrappers (`Image`, `ImageView`, `Framebuffer`, `RenderPass`, `QueryPool`),
  - `vku::InitStructHelper`,
  - helper shaders/constants (`kMeshMinimalGlsl`, shader stage helpers).

### Integration role
This chunk validates that the layer’s dynamic-state tracking:
1. Enforces “must-set-before-draw” requirements,
2. Handles feature/extension-conditional VUID paths,
3. Correctly invalidates/requires state across subpass and pipeline topology changes,
4. Emits warnings for non-fatal spec guidance cases.

### Risks and fragility
- **Feature matrix sensitivity:** many tests skip on unsupported features; coverage varies by driver/device.
- **Conformance/version conditionals:** e.g., `RebindSamePipeline` behavior gated by driver conformance version; may hide regressions on newer drivers.
- **VUID/string coupling:** tests depend on exact validation message/VUID; brittle to spec/message refactors.
- **Complex interaction paths:** multiview, mesh pipeline, and dynamic rendering interactions can regress if state invalidation logic changes.

### Study notes
- Treat this file as a map of dynamic-state invariants: each test name usually states the rule being checked.
- For debugging failures, first inspect:
  1. which dynamic states were declared in pipeline creation,
  2. which were actually set before draw,
  3. whether a subpass/pipeline transition invalidated prior state.
- The multiview and mesh invalidation tests are high-value regression guards for state-lifetime logic, not just parameter validation.
