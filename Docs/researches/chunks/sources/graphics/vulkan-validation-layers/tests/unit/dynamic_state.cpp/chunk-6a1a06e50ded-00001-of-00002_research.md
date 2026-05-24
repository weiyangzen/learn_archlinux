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
