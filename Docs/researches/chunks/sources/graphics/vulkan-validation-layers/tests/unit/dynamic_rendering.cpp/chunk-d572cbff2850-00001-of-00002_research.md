## `sources/graphics/vulkan-validation-layers/tests/unit/dynamic_rendering.cpp` (chunk 1/2)

### Purpose
This chunk is a large **negative test suite** for Vulkan dynamic rendering validation.  
It intentionally constructs invalid API usage and verifies expected validation IDs (VUIDs) via `m_errorMonitor`.

### Important symbols and configuration
- `class NegativeDynamicRendering : public DynamicRenderingTest`
- Test registration via `TEST_F(...)` for many scenarios.
- Common setup gates:
  - `Init()` / `InitBasicDynamicRendering()`
  - `SetTargetApiVersion(...)`
  - `AddRequiredExtensions(...)`, `AddOptionalExtensions(...)`
  - `AddRequiredFeature(...)`
  - `RETURN_IF_SKIP(...)` and `GTEST_SKIP()` for capability-dependent paths.
- Validation assertion pattern:
  - `m_errorMonitor->SetDesiredError("VUID-...")`
  - command invocation
  - `m_errorMonitor->VerifyFound()`

### Dependency and helper surface
- Vulkan core + many extensions (dynamic rendering, mixed samples, fragment shading rate, fragment density map, shader tile image, GPL, sync2, etc.).
- Internal test utilities:
  - `vku::InitStructHelper()` for struct init/chaining
  - `vkt::Image`, `vkt::ImageView`, `vkt::CommandBuffer`, `vkt::RenderPass`, `vkt::Pipeline`
  - `CreatePipelineHelper` for graphics pipeline assembly
  - fixture helpers like `GetSimpleSuspendInfo()/GetSimpleResumeInfo()`.

### Integration role in repo
- Acts as a regression guard for dynamic-rendering-related validation logic in the validation layers.
- Encodes expected behavior for:
  - command buffer inheritance and secondary CB execution rules
  - pipeline/rendering format/count/sample compatibility
  - attachment layout/usage/resolve legality
  - extension-specific pNext chains (FSR/FDM/device-group/shader tile)
  - suspend/resume sequencing across command buffers and submit paths (`QueueSubmit`, `QueueSubmit2`).

### Risks and maintenance concerns
- Very high spec coupling: VUID renumbering or rule changes can cause broad churn.
- Feature/extension combinatorics increase flakiness risk across drivers and profiles.
- Many overflow/limit-bound tests (`vvl::kU32Max`, max framebuffer extents) are sensitive to platform behavior.
- Chunk ends mid-test (`ExecuteCommandsWithNonNullRenderPass`), so full context is incomplete here.

### Study notes
- Best read by thematic clusters instead of linearly:
  1. Pipeline creation vs `VkPipelineRenderingCreateInfo` compatibility.
  2. `BeginRendering` attachment/layout/resolve validation.
  3. Draw-time compatibility checks (`CmdDraw` VUIDs).
  4. Secondary command buffer inheritance/execute compatibility.
  5. Suspend/resume state-machine and submit-time validation.
- This file is effectively a map from spec rules to concrete failing call patterns; VUID strings are the key index for cross-referencing layer code and spec text.
