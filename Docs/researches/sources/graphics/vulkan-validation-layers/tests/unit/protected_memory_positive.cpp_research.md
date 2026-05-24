# Research: sources/graphics/vulkan-validation-layers/tests/unit/protected_memory_positive.cpp

Source group: `group-022146-7c042fe80cb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/protected_memory.cpp`

**Purpose**
- Negative validation coverage for Vulkan protected-memory rules across core (`1.1/1.3`) and multiple extensions.
- Confirms specific VUIDs are emitted for invalid protected/unprotected queue, memory, resource, pipeline, and command usage.

**Important symbols/configuration**
- Test fixture: `NegativeProtectedMemory : VkLayerTest`.
- Common setup controls:
  - `SetTargetApiVersion(...)`
  - `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`
  - `InitFramework()`, `Init()`, `InitState(..., VK_COMMAND_POOL_CREATE_PROTECTED_BIT)`
- Validation harness patterns:
  - `m_errorMonitor->SetDesiredError(...)`
  - `SetUnexpectedError(...)` to isolate intended VUIDs
- Major themes by test group:
  - Queue/device creation and queue retrieval (`vkCreateDevice`, `vkGetDeviceQueue(2)`).
  - Protected vs unprotected memory/resource binding (`vkBindBufferMemory`, `vkBindImageMemory`).
  - Protected submit semantics (`VkProtectedSubmitInfo`, `vkQueueSubmit`).
  - `VK_EXT_pipeline_protected_access` + GPL interactions.
  - Command validity in protected/unprotected command buffers (copy/blit/draw/query/resolve).
  - Ray tracing/ray query restrictions in protected contexts.
  - `VK_EXT_zero_initialize_device_memory` incompatibility with protected memory.
  - `VK_KHR_device_address_commands` restrictions and `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR` flag checks.

**Dependencies**
- Local test framework/helpers:
  - `layer_validation_tests.h`, `pipeline_helper.h`, `render_pass_helper.h`
  - `vkt::*` wrappers (`Buffer`, `Image`, `DeviceMemory`, `Pipeline`, `CommandBuffer`, etc.)
- Vulkan feature/extension coverage includes:
  - `VK_KHR_get_physical_device_properties2`
  - `VK_EXT_pipeline_protected_access`
  - `VK_EXT_graphics_pipeline_library`
  - `VK_KHR_device_address_commands`
  - ray tracing/query, mesh shader, descriptor buffer, zero-init device memory, etc.

**Integration role**
- Acts as a broad regression matrix for validation-layer protected-memory logic, including extension cross-interactions and newer command families.
- Protects against spec conformance regressions when VUID logic or feature gating changes.

**Risks / fragility**
- Heavy hardware/driver dependence: many `GTEST_SKIP()` paths (queue family shape, memory types, `protectedNoFault`, feature presence).
- VUID-string coupling is brittle when spec text/VUID mapping changes.
- Multi-error call sites can become flaky if extra diagnostics appear (mitigated with `SetUnexpectedError`, but still sensitive).

**Study notes**
- `protectedNoFault` is a key branch: several operations become undefined-value behavior rather than validation errors, so tests invert expectations.
- Useful to cluster mentally by “object lifecycle”:
  1. Device/queue creation,
  2. Resource/memory compatibility,
  3. Command-buffer protection domain,
  4. Extension-specific protected constraints.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/protected_memory_positive.cpp`

**Purpose**
- Positive sanity test for mixed protected/unprotected queues in one device and correct retrieval via `vkGetDeviceQueue2`.

**Important symbols/configuration**
- Fixture: `PositiveProtectedMemory`.
- Single test: `MixProtectedQueue`.
- Requires Vulkan `1.1` + `VK_KHR_get_physical_device_properties2`.
- Finds queue family with `VK_QUEUE_PROTECTED_BIT` and `queueCount > 1`.
- Creates two queue create infos for same family:
  - one with `VK_DEVICE_QUEUE_CREATE_PROTECTED_BIT`
  - one without
- Retrieves both via `VkDeviceQueueInfo2.flags` variants.

**Dependencies**
- `layer_validation_tests.h` and shared harness APIs.
- Protected memory feature query through `GetPhysicalDeviceFeatures2`.

**Integration role**
- Counterpart to negative queue tests: ensures valid mixed configuration is accepted, preventing over-validation.

**Risks / fragility**
- Availability-dependent (requires specific queue family characteristics), so portability relies on skip path.
- Narrow scope (single scenario), so it validates one “known-good” path rather than broad behavior.

**Study notes**
- This file is intentionally minimal; its value is guarding against regressions where validation incorrectly treats mixed queue configs as duplicates/invalid.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/push_descriptor.cpp`

**Purpose**
- Negative validation suite for push descriptors (KHR and Vulkan 1.4 promoted forms), including update templates and newer command variants.

**Important symbols/configuration**
- Fixture: `NegativePushDescriptor`.
- Core misuse classes covered:
  - Invalid `VkDescriptorBufferInfo` (`offset`, `range`, bounds).
  - Destroyed/incompatible descriptor set layouts used by push commands.
  - Invalid set index / non-push set / OOB set.
  - Descriptor type mismatches and missing required write payloads (`pImageInfo` null, etc.).
  - Illegal allocation of push descriptor sets.
  - Invalid descriptor update template creation parameters (`templateType`, bind point, set index, layout compatibility).
  - Queue-family / command-buffer capability mismatches.
  - Mutable descriptor and layout-flag incompatibilities.
  - Vulkan 1.4 feature-path checks (`vkCmdPushDescriptorSet`, `vkCreateDescriptorUpdateTemplate` non-KHR variants).
  - `VkPushDescriptorSetInfo` (`CmdPushDescriptorSet2KHR`) validation.
- Strong use of explicit VUID assertions through `m_errorMonitor`.

**Dependencies**
- Headers: `layer_validation_tests.h`, `descriptor_helper.h`, `utils/cast_utils.h`.
- Extensions/features:
  - `VK_KHR_push_descriptor`
  - `VK_KHR_descriptor_update_template`
  - `VK_KHR_maintenance_3`, `VK_KHR_maintenance_6`
  - `VK_EXT_mutable_descriptor_type`, `VK_EXT_descriptor_indexing`
  - `VK_NV_per_stage_descriptor_set`
  - Vulkan 1.4 `pushDescriptor` feature path.

**Integration role**
- Primary conformance guard for descriptor-state validation involving push descriptors and template-based descriptor writes.

**Risks / fragility**
- High VUID-string sensitivity; spec updates can break expected-error matching.
- Some tests intentionally trigger multiple errors from one call; ordering/extra errors may vary across implementations.
- A few platform-guarded skips (`__ANDROID__`) indicate known instability areas.

**Study notes**
- Good map for push-descriptor rules:
  1. Layout creation constraints,
  2. Write payload validity,
  3. Template construction constraints,
  4. Command recording context constraints,
  5. 1.4 promotion behavior differences.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/push_descriptor_positive.cpp`

**Purpose**
- Positive/acceptance coverage for legal push-descriptor usage patterns, including KHR and Vulkan 1.4 APIs.

**Important symbols/configuration**
- Fixture: `PositivePushDescriptor`.
- Valid scenarios include:
  - `dstSet` ignored semantics in push writes (`NullDstSet`, `WriteDescriptorSetNotAllocated`).
  - Using push and non-push sets together correctly (`UnboundSet`, `SetUpdatingSetNumber`).
  - Immutable sampler handling and sampler/image split descriptors.
  - Valid template-based push descriptor updates (`CmdPushDescriptorSetWithTemplateKHR`, `CmdPushDescriptorSetWithTemplate2`).
  - Handling multiple set layouts and set indices in pipeline layout.
  - Ignoring irrelevant `pImmutableSamplers` for non-sampler descriptor types.
- One disabled test: `DISABLED_PushDescriptorSetInfoPerStage` (not currently active).

**Dependencies**
- Headers: `layer_validation_tests.h`, `pipeline_helper.h`, `descriptor_helper.h`.
- Extensions/features:
  - `VK_KHR_push_descriptor`
  - `VK_KHR_descriptor_update_template`
  - Vulkan `1.4` `pushDescriptor` feature path
  - optional modern command path (`CmdPushDescriptorSetWithTemplate2`).

**Integration role**
- Ensures validation layers do not emit false positives for legitimate push-descriptor workflows.
- Complements negative suite by locking in accepted behavior across API variants.

**Risks / fragility**
- Some tests rely on implementation quirks/order (e.g., note about pipeline bind before push on Intel).
- Disabled test indicates an area where positive coverage exists conceptually but is not enforcing CI behavior right now.

**Study notes**
- Pair this with `push_descriptor.cpp` to understand exact “invalid vs valid” boundaries for:
  - ignored `dstSet`,
  - template/layout compatibility,
  - promoted 1.4 command usage.

