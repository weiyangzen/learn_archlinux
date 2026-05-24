# Research: sources/graphics/vulkan-validation-layers/tests/unit/device_generated_commands_positive.cpp

Source group: `group-022119-4db44251bd8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/device_feature_property.cpp`
- **Purpose:** Negative validation coverage for `vkCreateDevice` feature/property rules, especially cross-feature dependencies, promoted-feature extension rules, and invalid `pNext`/`pEnabledFeatures` combinations.
- **Important symbols/config:** `NegativeDeviceFeatureProperty`, `InitDeviceFeatureProperty()`, shared `m_second_device_ci`, and per-test `SetTargetApiVersion`, `AddRequiredExtensions`, `AddRequiredFeature`, `GetPhysicalDeviceFeatures2/Properties2`, `m_errorMonitor->SetDesiredError(...)`.
- **Dependencies:** GoogleTest, Vulkan core headers, `layer_validation_tests.h`, helper wrappers (`vku::InitStructHelper`, `vkt::QueueCreateInfoArray`, `vkt::PhysicalDevice`).
- **Integration role:** Acts as a spec/VUID guardrail for device-creation validation logic; catches regressions in feature implication checks and extension/API-version interactions.
- **Risks:** High VUID brittleness as spec evolves; many capability-gated tests can skip on limited hardware; platform loader noise (`"Failed to create device chain"`) requires `SetUnexpectedError` handling.
- **Study notes:** Read by scenario groups: shading-rate dependencies, sparse atomic dependencies, promoted feature/extension conflicts (1.1/1.2/1.4), mixed old/new feature structs, and robust buffer access update-after-bind constraints.

## `sources/graphics/vulkan-validation-layers/tests/unit/device_feature_property_positive.cpp`
- **Purpose:** Positive coverage ensuring valid feature/property usage is accepted.
- **Important symbols/config:** `PositiveDeviceFeatureProperty`, `InitDeviceFeatureProperty()`, tests `VertexAttributeDivisor` and `PropertyWithoutExtension`.
- **Dependencies:** Same core test framework and Vulkan helpers as negative file.
- **Integration role:** Prevents false positives in layer validation for benign feature-chain/property-query patterns.
- **Risks:** Narrow scope (few tests) compared to negative coverage; may miss future permissive-path regressions.
- **Study notes:** `PropertyWithoutExtension` is a useful reminder that querying property structs via `vkGetPhysicalDeviceProperties2` is broader than enabling corresponding extensions.

## `sources/graphics/vulkan-validation-layers/tests/unit/device_generated_commands.cpp`
- **Purpose:** Large negative suite for `VK_EXT_device_generated_commands` (DGC), covering creation, update, memory requirements queries, preprocess/execute behavior, shader-object mode, and descriptor-heap interactions.
- **Important symbols/config:** `NegativeDeviceGeneratedCommands` (inherits `DeviceGeneratedCommandsTest`), `InitBasicDeviceGeneratedCommands()`, `SetPreProcessBuffer(...)`, extensive `VkIndirect*` token/layout/set structs, and many VUID-targeted failure checks.
- **Dependencies:** Test framework plus `descriptor_helper.h`, `pipeline_helper.h`, `shader_object_helper.h`, `shader_templates.h`; heavy use of helper wrappers (`vkt::IndirectExecutionSet`, `vkt::IndirectCommandsLayout`, `CreatePipelineHelper`, `CreateComputePipelineHelper`).
- **Integration role:** Core regression net for DGC validation logic across pipeline path and shader-object path, including dynamic state, stage matching, address validity, and descriptor-heap flag compatibility.
- **Risks:** Very high complexity and feature-matrix dependence (many extension/feature gates and property-dependent branches); skip-heavy on unsupported devices; fragile against spec/VUID renumbering.
- **Study notes:** Best studied by lifecycle: (1) IES/layout creation, (2) IES updates, (3) memory requirements, (4) preprocess/execute command-time validation, (5) descriptor-heap + shader-object special rules.

## `sources/graphics/vulkan-validation-layers/tests/unit/device_generated_commands_positive.cpp`
- **Purpose:** Positive-path DGC coverage plus shared DGC setup helpers.
- **Important symbols/config:** `DeviceGeneratedCommandsTest::InitBasicDeviceGeneratedCommands()` (required extensions/features + shader-stage support checks) and `SetPreProcessBuffer(...)` (queries preprocess size, allocates preprocess buffer with device address usage if needed).
- **Dependencies:** Test framework, pipeline/shader-object helpers, generated function pointers.
- **Integration role:** Confirms valid DGC usage is accepted for pipeline and shader-object flows; includes regression tests tied to known issues.
- **Risks:** Helper correctness is central; mistakes in preprocess allocation/usage flags would invalidate many tests; still device-capability dependent.
- **Study notes:** Treat this as the “known-good reference” for constructing DGC command info and preprocess buffers before interpreting failures in negative tests.

## `sources/graphics/vulkan-validation-layers/tests/unit/device_queue.cpp`
- **Purpose:** Negative validation for device queue creation/usage, queue-family compatibility, queue counts/priorities, and queue-related device-create parameter rules.
- **Important symbols/config:** `NegativeDeviceQueue`; tests around invalid `queueFamilyIndex`, duplicate queue create infos, mismatched global priority, invalid priority range, wrong queue family submit, command pool family mismatch, maintenance9/no-queue constraints, and internally synchronized queue flags.
- **Dependencies:** Test framework and pipeline helpers.
- **Integration role:** Protects queue-related validation paths from regressions in both creation-time and submit-time checks.
- **Risks:** Multi-queue-family assumptions can cause skips; one test is disabled pending loader behavior; some checks depend on optional extensions/features (maintenance9, global priority, internally synchronized queues).
- **Study notes:** Distinguish create-time VUIDs (`VkDeviceCreateInfo` / `VkDeviceQueueCreateInfo`) from runtime VUIDs (`vkQueueSubmit`, `vkCmdBindPipeline`, `vkCreateCommandPool`).

## `sources/graphics/vulkan-validation-layers/tests/unit/device_queue_positive.cpp`
- **Purpose:** Positive queue behavior coverage for edge-valid scenarios.
- **Important symbols/config:** `PositiveDeviceQueue`; `NoQueues` (maintenance9-enabled device with zero queues still allowing some operations) and `QueueFamilyIndexDifferentCreateFlags` (same family split across different queue create flags when feature/extension is enabled).
- **Dependencies:** Test framework and shader helper.
- **Integration role:** Counterbalances negative queue tests to ensure layer does not over-reject valid queue creation patterns.
- **Risks:** Small test count; coverage focused on specific spec edges rather than broad queue usage matrix.
- **Study notes:** Useful for understanding newer queue model exceptions introduced by `VK_KHR_maintenance9` and `VK_KHR_internally_synchronized_queues`.

