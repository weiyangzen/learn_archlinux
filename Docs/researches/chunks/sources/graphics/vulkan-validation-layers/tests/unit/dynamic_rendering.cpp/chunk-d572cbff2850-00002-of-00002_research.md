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
