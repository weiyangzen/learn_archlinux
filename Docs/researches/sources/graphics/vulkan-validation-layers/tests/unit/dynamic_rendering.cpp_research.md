# Research: sources/graphics/vulkan-validation-layers/tests/unit/dynamic_rendering.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/tests/unit/dynamic_rendering.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/dynamic_rendering.cpp/chunk-d572cbff2850-00001-of-00002_research.md` |
| 2 | 262144-398950 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/dynamic_rendering.cpp/chunk-d572cbff2850-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d572cbff2850-00001-of-00002`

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

### Chunk 2: `chunk-d572cbff2850-00002-of-00002`

## `sources/graphics/vulkan-validation-layers/tests/unit/dynamic_rendering.cpp` (CHUNK `d572cbff2850-00002-of-00002`)

### Purpose
This chunk is a large negative-test matrix for Vulkan dynamic rendering validation. It intentionally records invalid command buffer/rendering/pipeline states and asserts specific VUIDs via `m_errorMonitor`, especially around `vkCmdBeginRendering`, `vkCmdExecuteCommands`, and draw-time compatibility checks.

### Important symbols and configuration
- Test fixture: `TEST_F(NegativeDynamicRendering, ...)`
- Core harness calls:
- `InitBasicDynamicRendering()`, `Init()`, `InitRenderTarget()`, `InitDynamicRenderTarget()`
- `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`, optional extension gates
- `m_errorMonitor->SetDesiredError(...)`, `VerifyFound()`, plus occasional `SetUnexpectedError(...)`
- Frequently validated structs:
- `VkRenderingInfo`, `VkRenderingAttachmentInfo`
- `VkCommandBufferInheritanceRenderingInfo` / `VkCommandBufferInheritanceInfo`
- `VkPipelineRenderingCreateInfo`
- Extension-specific pNext structs (e.g., custom resolve, striped render pass, maintenance10 attachment flags, feedback loop, ARM counters)
- Common failure classes in this chunk:
- Primary/secondary inheritance mismatches (flags, formats, sample counts, viewMask)
- Begin/End rendering lifecycle misuse
- Pipeline-rendering format/viewMask legality
- Attachment usage/swizzle/resolve constraints
- Feature/extension contract violations

### Dependencies
- Vulkan Validation Layers test framework (`vkt::Image`, `vkt::ImageView`, `vkt::CommandBuffer`, `CreatePipelineHelper`, etc.)
- Vulkan extension feature surface covered here includes:
- `VK_EXT_custom_resolve`
- `VK_ARM_render_pass_striped`
- `VK_KHR_maintenance10`
- `VK_KHR_dynamic_rendering_local_read`
- `VK_EXT_attachment_feedback_loop_layout`
- `VK_EXT_descriptor_heap`
- `VK_ARM_performance_counters_by_region`
- `VK_EXT_legacy_dithering`
- `VK_EXT_fragment_density_map`, `VK_KHR_fragment_shading_rate`, and others

### Integration role
This chunk acts as regression coverage for many dynamic-rendering validation paths across stateless/stateful checks, command recording rules, and extension pNext validation. It is effectively a spec-to-test mapping through explicit VUID assertions.

### Risks and maintenance notes
- High brittleness: many tests are tightly coupled to exact VUID strings and extension behavior.
- Capability-dependent branching (`GTEST_SKIP`) can hide regressions on limited hardware.
- One test is explicitly disabled (`DISABLED_RenderingAttachmentFeedbackLoopMissingFlags`) with linked issue `#11644`, indicating known coverage gap.
- There is apparent duplication between `CreateGraphicsPipeline` and `CreateGraphicsPipelineNoInfo` bodies in this chunk; verify whether intentional or stale copy.

### Study notes
- Best way to read this file is by clusters:
- Secondary command buffer inheritance compatibility (`06025`-`06037`, etc.)
- Begin/End rendering misuse (`06161`, `06170`, `06171`, begin/end twice)
- Pipeline rendering parameter legality (`06577`-`06589`, `06061`)
- Newer extension-specific dynamic rendering checks (custom resolve `1151x/1186x`, maintenance10 `1175x`, ARM striped/counters `094xx/1181x`)
- The chunk starts mid-function and is partial by definition; prior-file setup/helpers are not visible here.
