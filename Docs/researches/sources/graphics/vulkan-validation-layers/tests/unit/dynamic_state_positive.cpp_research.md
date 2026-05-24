# Research: sources/graphics/vulkan-validation-layers/tests/unit/dynamic_state_positive.cpp

Source group: `group-022121-603055c36b75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/dynamic_state_positive.cpp`

**Purpose**
- Positive-path regression suite for dynamic graphics state validation, ensuring Vulkan Validation Layers do **not** emit false errors for legal dynamic-state usage across many extensions/features.

**Important symbols / configuration**
- `DynamicStateTest::InitBasicExtendedDynamicState()` centralizes enabling `VK_EXT_extended_dynamic_state` + `extendedDynamicState` feature.
- `PositiveDynamicState` fixture hosts many `TEST_F` cases focused on valid command ordering/state interactions.
- Heavy use of `CreatePipelineHelper`, `RenderPassSingleSubpass`, `InitRenderTarget`, and dynamic setters like `vk::CmdSet*EXT`.
- Frequent feature/extension gates: `VK_EXT_extended_dynamic_state(1/2/3)`, `VK_EXT_vertex_input_dynamic_state`, `VK_KHR_dynamic_rendering`, `VK_EXT_blend_operation_advanced`, `VK_EXT_depth_bias_control`, `VK_EXT_discard_rectangles`, etc.
- Multiple tests encode known regressions via issue links (e.g., #8028, #8458, #8444, #8378, #7858).

**Dependencies**
- Test framework headers: `layer_validation_tests.h`, `pipeline_helper.h`, `render_pass_helper.h`.
- Vulkan helper wrappers/types: `vkt::Image/Buffer/Framebuffer/RenderPass/CommandBuffer`, `vku::InitStructHelper`.
- Vulkan device feature/property queries (`GetPhysicalDeviceProperties2`, extension version checks).

**Integration role**
- Acts as a “false-positive shield” for state-tracking logic in graphics pipeline validation.
- Exercises transitions between static pipeline state and dynamic overrides, including corner combinations (null state blocks, disabled toggles, partial attachment updates, render-pass vs dynamic-rendering paths).

**Risks**
- Very broad file: future spec shifts or VUID remapping can break many tests at once.
- Some tests are subtle and easy to misread (`m_errorMonitor->VerifyFound()` appears in a nominally positive file for specific expected behavior paths).
- High dependence on device capabilities/features can reduce coverage on limited CI hardware (many `GTEST_SKIP()` paths).

**Study notes**
- Best read by state families: vertex input, depth/stencil, blending, discard rectangles, rasterization samples, line/tessellation/feedback loop.
- Useful reference for legal ordering rules: set-before-bind behavior, omitted dynamic commands when state is irrelevant, and feature-conditional exemptions.


## `sources/graphics/vulkan-validation-layers/tests/unit/event.cpp`

**Purpose**
- Negative-path suite for Vulkan event synchronization validation (`vkCmdSetEvent*`, `vkCmdWaitEvents*`, `vkCmdResetEvent*`, host `vkSetEvent/vkResetEvent`), asserting correct VUIDs for invalid usage.

**Important symbols / configuration**
- `NegativeEvent : public SyncObjectTest`.
- Core pattern: `m_errorMonitor->SetDesiredError("VUID-...")` before invalid API call, then `VerifyFound()`.
- Covers legacy sync and sync2 (`VK_KHR_synchronization2` / Vulkan 1.3), plus maintenance8/9 asymmetric-event behaviors.
- Strong emphasis on stage-mask provenance/matching across command buffers, submits, secondary command buffers, and host/device boundaries.
- Inter-queue misuse tests expect `UNASSIGNED-SubmitValidation-WaitEvents-WrongQueue`.

**Dependencies**
- `layer_validation_tests.h` test framework and synchronization fixture utilities.
- Queue/command abstractions from `vkt::*`.
- Extension/feature gates: `synchronization2`, `maintenance8`, `maintenance9`, multi-queue availability checks.

**Integration role**
- Verifies both record-time and submit-time validation paths for event state tracking.
- Protects against regressions in cross-CB/cross-submit dependency resolution and stage-mask compatibility checks.

**Risks**
- Many tests are timing/order-sensitive by design; submit-time tracking bugs can produce cascading failures.
- VUID strings are hard-coded; spec renumbering can cause brittle failures.
- One test is intentionally disabled due to device-loss behavior and known TSAN instability, indicating flaky/high-risk territory.

**Study notes**
- Read as categories: stage-mask mismatch, host-stage misuse, queue ownership/cross-queue violations, sync2 dependency-flag correctness, asymmetric-event constraints.
- Good map of where validation happens: some errors at `CmdExecuteCommands`, others deferred to queue submit.


## `sources/graphics/vulkan-validation-layers/tests/unit/event_positive.cpp`

**Purpose**
- Positive companion to `event.cpp`: proves valid event synchronization patterns pass without validation errors, including tricky multi-submit and secondary-CB scenarios.

**Important symbols / configuration**
- `PositiveEvent : public SyncObjectTest`.
- Tests mirror negative counterparts: matching stage masks, proper host signaling for host waits, valid inter-queue patterns where wait is satisfied by same-queue set.
- Includes sync2 and maintenance9 asymmetric event flows with valid dependency flags/structures.
- Uses direct `vk::Cmd*` calls and `vkt::CommandBuffer` helpers to validate both API-level and wrapper paths.

**Dependencies**
- Same sync test harness as negative suite.
- Feature/extension gates for `synchronization2` and `maintenance9`.
- Multi-queue fixture setup (`all_queue_count_`, `m_second_queue`).

**Integration role**
- Guards against over-validation/false positives and validates resolution logic for “who signaled the event” across batch and queue boundaries.
- Complements negative tests to define accepted behavior envelope.

**Risks**
- Some tests intentionally allow specific failures (`SetAllowedFailureMsg`) to keep submit validation focused; could hide unrelated regressions if overused.
- Multi-queue requirements can skip on constrained environments, reducing exercised surface.

**Study notes**
- Pair each positive case with the analogous negative case in `event.cpp` to understand exact rule boundary.
- Especially useful for submit-time semantics: when record-time validity is insufficient and queue history matters.


## `sources/graphics/vulkan-validation-layers/tests/unit/external_memory_metal.cpp`

**Purpose**
- Metal-platform-specific negative tests for `VK_EXT_external_memory_metal`, focused on allocation/export/import contract correctness and handle-type validation.

**Important symbols / configuration**
- Entire file guarded by `#ifdef VK_USE_PLATFORM_METAL_EXT`.
- Helper overloads:
  - `FindSupportedExternalMemoryHandleTypesMetal(...VkBufferCreateInfo...)`
  - `FindSupportedExternalMemoryHandleTypesMetal(...VkImageCreateInfo...)`
- Helpers probe only Metal handle types to avoid invalid queries when unrelated external-memory extensions are absent.
- `NegativeExternalMemoryMetal : public VkLayerTest` with tests for:
  - missing required dedicated allocation structs,
  - invalid dedicated image linkage on import,
  - invalid non-zero import allocation size,
  - exporting/getting handles without matching creation/export type,
  - requesting non-Metal handle types.

**Dependencies**
- `layer_validation_tests.h`, `external_memory_sync.h`, math/container utilities.
- Vulkan external-memory queries (`GetPhysicalDeviceExternalBufferProperties`, `GetPhysicalDeviceImageFormatProperties2`) and Metal handle APIs (`GetMemoryMetalHandleEXT`).
- Requires `VK_KHR_dedicated_allocation` + `VK_EXT_external_memory_metal`.

**Integration role**
- Ensures platform backend validation for Metal interop remains strict and spec-compliant.
- Provides targeted coverage where generic external-memory tests are insufficient due to handle-type/extension matrix constraints.

**Risks**
- Platform-gated: no coverage outside Metal builds.
- Handle-type derivation via bit operations (`handle_type ^ metal_types`, `~metal_types`) is compact but easy to misinterpret; future enum changes may need careful review.
- VUID-specific expectations are brittle to spec wording/number updates.

**Study notes**
- Start with helper functions: they define what “supported/valid” means before each negative assertion.
- Most failures are `VkMemoryAllocateInfo::pNext` contract violations or handle-type mismatch invariants; track these as a checklist for external-memory interop debugging.

