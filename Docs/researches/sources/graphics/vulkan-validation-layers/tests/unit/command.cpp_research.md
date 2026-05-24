# Research: sources/graphics/vulkan-validation-layers/tests/unit/command.cpp

Source group: `group-022110-b3cf8bf4f2bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/command.cpp`

### Purpose
Large negative-test suite for Vulkan command-related validation in `VkLayerTest` infrastructure.  
It intentionally records/submits invalid command usage and asserts expected validation messages (mostly exact VUIDs), covering command buffer lifecycle, draw/dispatch rules, clear/resolve behavior, extension-specific command rules, and feature-gated behavior.

### Important symbols and configuration
- `class NegativeCommand : public VkLayerTest {}`: test fixture for all cases.
- Common test pattern:
  - `RETURN_IF_SKIP(Init(...))`, optional `SetTargetApiVersion(...)`
  - `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`
  - optional `InitRenderTarget()`
  - inject bad call sequence
  - `m_errorMonitor->SetDesiredError("VUID-...")` + `VerifyFound()`
- Heavy helpers:
  - `CreatePipelineHelper`, `CreateComputePipelineHelper`
  - `OneOffDescriptorSet`, `vkt::Buffer/Image/ImageView/Sampler/...`
  - `RenderPassSingleSubpass`, `vkt::Framebuffer`
- Significant focus areas:
  - command pool/command buffer ownership, begin/end/reset, one-time submit violations
  - render-pass scope constraints (`CmdDraw`, `CmdClearAttachments`, `CmdDispatch`)
  - index buffer state and bounds (`DrawIndexed`, `DrawMultiIndexedEXT`)
  - push constants creation and command-time range/stage checks
  - clear image/depth-stencil attachment/layout/aspect/range validation
  - `CmdResolveImage`/`CmdResolveImage2KHR` across sample count, format, layout, subresource, aspect, and maintenance10 resolve mode rules
  - extension paths: `VK_EXT_multi_draw`, `VK_KHR_maintenance5/6/10`, `VK_KHR_copy_commands2`, `VK_EXT_conditional_rendering`, `VK_NV_*`, etc.

### Dependencies
- Internal test framework headers:
  - `layer_validation_tests.h`, `pipeline_helper.h`, `descriptor_helper.h`, `render_pass_helper.h`
- Generated Vulkan dispatch wrapper:
  - `generated/vk_function_pointers.h`
- Vulkan validation layer runtime + VUID string matching behavior.
- Some tests depend on special environments:
  - Mock ICD (`IsPlatformMockICD()`)
  - device profile layer hooks (`LoadDeviceProfileLayer`).

### Integration role
This file is a core regression shield for command validation logic.  
When validation code changes, these tests confirm:
- expected VUID emission still occurs
- feature/extension gating is enforced
- command state tracking (recording, render pass scope, resource validity) remains correct.

### Risks and fragility
- String-tight VUID assertions are brittle to spec/VUID renames.
- Multi-error tests can be order-sensitive or noisy across drivers.
- Many `GTEST_SKIP` branches reduce coverage on limited hardware.
- Extension-heavy paths can silently lose coverage if feature probing changes.
- Duplicate/near-duplicate scenarios increase maintenance burden.

### Study notes
- Good reference for “how validation tests are authored” in this repo.
- Useful map of command-related VUIDs by API call family.
- For new tests, mirror the established arrange/act/assert pattern and keep each invalid condition isolated unless explicitly testing multi-error behavior.

