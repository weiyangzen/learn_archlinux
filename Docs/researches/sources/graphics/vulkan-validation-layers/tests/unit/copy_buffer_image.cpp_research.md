# Research: sources/graphics/vulkan-validation-layers/tests/unit/copy_buffer_image.cpp

Source group: `group-022112-1f6f90419652`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/unit/copy_buffer_image.cpp`

**Purpose**
- Large negative-test suite for Vulkan copy-related commands, mainly `vkCmdCopyImage*`, `vkCmdCopyBuffer*`, `vkCmdBlitImage*`, `vkCmdResolveImage*`, plus newer indirect/device-address copy paths.
- Verifies that Validation Layers emit expected VUIDs for invalid copy regions, layouts, formats, aspects, queue capabilities, usage flags, memory binding, and feature/extension gating.

**Important symbols/configuration**
- `class NegativeCopyBufferImage : public VkLayerTest`
- Constants:
- `kSrcDstUsage = VK_IMAGE_USAGE_TRANSFER_SRC_BIT | VK_IMAGE_USAGE_TRANSFER_DST_BIT`
- `kSrcDstFeature = VK_FORMAT_FEATURE_TRANSFER_SRC_BIT | VK_FORMAT_FEATURE_TRANSFER_DST_BIT`
- Core test pattern:
- `RETURN_IF_SKIP(Init())`, optional `SetTargetApiVersion(...)`, `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`
- Runtime format/feature checks via `vk::GetPhysicalDeviceFormatProperties` / helper predicates
- Command recording with `m_command_buffer.Begin()/End()`
- Validation assertions via `m_errorMonitor->SetDesiredError(...)`, `SetUnexpectedError(...)`, `VerifyFound()`

**Dependencies**
- `gtest` (`TEST_F`)
- Vulkan headers (`vulkan_core.h`)
- Test framework (`../framework/layer_validation_tests.h`) and wrappers (`vkt::Image`, `vkt::Buffer`, `vkt::CommandBuffer`, etc.)
- Vulkan utility init helpers (`vku::InitStructHelper`)
- Validation test harness objects (`m_device`, `m_command_buffer`, `m_errorMonitor`)

**Integration role**
- Acts as regression coverage for copy-validation logic in the Validation Layers.
- Encodes spec conformance as explicit VUID expectations across:
- Legacy copy commands and `*_2` variants
- Maintenance extensions (`maintenance1/5/8/9/10`)
- Compressed, depth/stencil, multi-planar, 1D/2D/3D, mip/layer edge cases
- Queue-family capability rules (graphics/compute/transfer constraints)
- New KHR copy-memory-indirect/device-address command validation

**Risks / maintenance concerns**
- High fragility to Vulkan spec/VUID renames; many tests hardcode exact VUID strings.
- Feature-dependent skips can reduce real execution coverage on limited hardware/drivers.
- Very broad file scope can make failures harder to localize quickly.
- Contains disabled tests (`DISABLED_*`) signaling known unresolved coverage gaps.
- Some tests assert multiple expected/unexpected errors; ordering/noise changes in layer output can cause brittle failures.

**Study notes**
- Best read by thematic clusters: buffer-image bounds/layout, compressed formats, depth/stencil + queues, multi-planar, image type/layer/mip rules, blit/resolve, indirect memory copy.
- Track API-version/extension gates per test; many assertions are version-specific.
- Cross-reference repeated VUID families (`0017x`, `079xx`, `102xx`, `117xx`) to understand evolving rule sets.
- The file is a practical map of “what copy validation should reject,” useful for both layer debugging and spec-rule onboarding.

