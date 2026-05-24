# Research: sources/graphics/vulkan-validation-layers/tests/unit/render_pass.cpp

Source group: `group-022150-60c850faf398`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/unit/render_pass.cpp`

**Purpose**
- Large negative-test suite for Vulkan render pass and framebuffer validation.
- Verifies that invalid render pass setup, begin/end usage, subpass/attachment layout rules, extension-feature interactions, and dynamic rendering edge cases emit expected VUIDs.
- Covers both legacy `VkRenderPassCreateInfo` and RP2 (`VkRenderPassCreateInfo2*`) paths.

**Important symbols/configuration**
- `class NegativeRenderPass : public VkLayerTest`
  - Central fixture for all tests in this file.
  - Helper `TestRenderPass2KHRCreate(...)` batches expected VUIDs then creates `vkt::RenderPass`.
- Core test helpers used repeatedly:
  - `CreateRenderPassTest(...)`, `CreateRenderPassBeginTest(...)`
  - `RenderPassSingleSubpass`, `RenderPass2SingleSubpass`
  - `ConvertVkRenderPassCreateInfoToV2KHR(...)`
- Feature/extension gating is explicit per test via:
  - `AddRequiredExtensions(...)`, `AddOptionalExtensions(...)`
  - `AddRequiredFeature(...)`
  - `RETURN_IF_SKIP(Init()/InitFramework()/InitState())`
- Error expectations are VUID-driven:
  - `m_errorMonitor->SetDesiredError(...)`
  - `SetUnexpectedError(...)` where multi-error ambiguity exists.

**Dependencies**
- GTest (`TEST_F`), Vulkan core headers, validation test framework utilities.
- Wrapper types and helpers from framework:
  - `vkt::*` objects (`RenderPass`, `Framebuffer`, `Image`, `ImageView`, `CommandBuffer`, etc.)
  - `vku::InitStructHelper`, conversion/cast utilities.
- Heavily depends on device capability queries (`FindSupported*Format`, physical limits/properties/features).

**Integration role**
- Acts as regression coverage for core render pass validation logic in Vulkan Validation Layers.
- Exercises many extension-specific branches: e.g. `KHR_create_renderpass2`, `KHR_separate_depth_stencil_layouts`, `KHR_synchronization2`, `EXT_multisampled_render_to_single_sampled`, `ARM_render_pass_striped`, `KHR_maintenance_10`, etc.
- Ensures validation behavior stays aligned with spec VUID mapping across API versions (1.1/1.2/1.3) and feature toggles.

**Risks / maintenance hotspots**
- High VUID churn risk: spec or layer updates can invalidate many expected strings.
- Multi-error scenarios are fragile; some tests intentionally suppress secondary errors (`SetUnexpectedError`) to stabilize assertions.
- Extensive extension-feature combinatorics increase flakiness on devices with partial support; many tests skip based on runtime capability.
- Some tests depend on hard-to-hit corner conditions (sample counts/formats/layout legality), so portability across drivers may vary.

**Study notes**
- Read in clusters by theme for faster understanding:
  - Attachment/subpass creation validity (indices, layouts, formats, samples).
  - Begin/end render pass command-time validity (areas, clear values, compatibility, active pass state).
  - Framebuffer compatibility and attachment usage/format/sample/layer rules.
  - Extension-focused suites (`CustomResolve`, `MultisampledRenderToSingleSampled*`, `RenderPassStriped*`, maintenance/sync2/depth-stencil-layout cases).
- The file is a strong VUID reference map for render pass validation expectations; searching by VUID in this file is an effective way to locate intended behavior.

