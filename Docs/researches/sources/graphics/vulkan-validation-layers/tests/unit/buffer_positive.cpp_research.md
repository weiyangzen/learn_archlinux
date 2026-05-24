# Research: sources/graphics/vulkan-validation-layers/tests/unit/buffer_positive.cpp

Source group: `group-022109-0906eabc24cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/buffer.cpp`

**Purpose**
- Negative validation suite for Vulkan buffer-related API usage.
- Intentionally triggers spec violations and checks expected VUID/error messages from validation layers.

**Important symbols/configuration**
- `class NegativeBuffer : public VkLayerTest`
- Harness controls: `RETURN_IF_SKIP(Init())`, `SetTargetApiVersion(...)`, `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`, `InitRenderTarget()`
- Error assertions: `m_errorMonitor->SetDesiredError(...)`, `SetAllowedFailureMsg(...)`, `VerifyFound()`
- Helpers/wrappers: `vkt::Buffer`, `vkt::BufferView`, `vkt::CommandBuffer`, `OneOffDescriptorSet`, `CreateBufferTest(...)`, `CreateBufferViewTest(...)`
- Heavy VUID coverage areas:
  - `vkCmdUpdateBuffer` / `vkCmdFillBuffer` alignment, size bounds, render-pass scope
  - `VkBufferViewCreateInfo` (usage compatibility, offset/range alignment, format support, max texel elements)
  - index/vertex buffer binding validity (`vkCmdBindIndexBuffer`, `vkCmdBindIndexBuffer2KHR`, `vkCmdBindVertexBuffers(2)`)
  - maintenance/extension behavior (`maintenance4/5/6/11`, `VK_EXT_texel_buffer_alignment`, `VK_EXT_conditional_rendering`, descriptor heap usage interactions)

**Dependencies**
- Framework headers: `layer_validation_tests.h`, `descriptor_helper.h`
- GoogleTest (`gtest`)
- Vulkan helper namespace/utilities (`vk::`, `vku::InitStructHelper`, device property queries)

**Integration role**
- Acts as regression guard for core-checks + stateless parameter validation paths.
- Confirms layer behavior across API versions/extensions and validates correct VUID routing for overlapping rules.

**Risks**
- Some checks rely on substring text (e.g., “is not a multiple of 4”), which is brittle to message wording changes.
- Many tests are feature/limit dependent and can skip on some GPUs/drivers, reducing effective coverage.
- Large-limit tests intentionally skip high-memory scenarios, so extreme-device paths may remain under-tested.
- Multi-error scenarios use `SetAllowedFailureMsg`; ordering/extra diagnostics can mask strictness issues if expectations drift.

**Study notes**
- This file is a good map of “what must fail” for buffer APIs; use it alongside spec VUID entries for quick rule lookup.
- The maintenance5/6 and flags2 tests are especially relevant for modern Vulkan 1.3+ behavior transitions.

---

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/buffer_positive.cpp`

**Purpose**
- Positive validation suite ensuring legal buffer usage does **not** trigger validation errors.
- Complements `buffer.cpp` by locking in accepted behavior and preventing false positives.

**Important symbols/configuration**
- `class PositiveBuffer : public VkLayerTest`
- Core tests:
  - valid queue-family ownership transfers (`OwnershipTransfers`)
  - valid texel-buffer alignment behavior in Vulkan 1.3 (`TexelBufferAlignmentIn13`)
  - valid `vkCmdBindIndexBuffer2KHR` sizing/offset use
  - maintenance6 null index buffer acceptance path
  - `VkBufferUsageFlags2CreateInfoKHR` correct/ignored-legacy-usage semantics
- Performance probes (disabled in CI):
  - `DISABLED_PerfGetBufferAddressWorstCase`
  - `DISABLED_PerfGetBufferAddressGoodCase`

**Dependencies**
- Framework headers: `layer_validation_tests.h`, `pipeline_helper.h`, `sync_helper.h`
- Vulkan device/queue abstractions (`vkt::Queue`, `vkt::CommandPool`, `vkt::Buffer`, `vkt::DeviceMemory`)
- API version + extension/feature gating similar to negative tests.

**Integration role**
- Prevents regressions where new checks accidentally reject valid usage.
- Verifies nuanced spec behavior (flags2 precedence over legacy `usage`, maintenance5/6 semantics).

**Risks**
- Disabled perf tests are not continuously exercised; map-performance regressions can slip in.
- Capability-based skips (format support, alignment properties, queue topology) can limit real CI signal on constrained hardware.
- Some “no-error expected” paths rely on harness-level failure detection rather than explicit per-call assertions.

**Study notes**
- Pair each positive case with its negative counterpart to understand intended boundary lines.
- The flags2 tests are key for interpreting modern buffer usage validation precedence rules.

