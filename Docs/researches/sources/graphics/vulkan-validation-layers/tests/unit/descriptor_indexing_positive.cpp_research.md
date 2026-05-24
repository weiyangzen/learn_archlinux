# Research: sources/graphics/vulkan-validation-layers/tests/unit/descriptor_indexing_positive.cpp

Source group: `group-022117-520cac4f74d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/descriptor_indexing.cpp`
- **Purpose:** Negative/unit validation coverage for descriptor indexing rules, mostly proving specific VUIDs trigger for invalid `VK_EXT_descriptor_indexing` usage.
- **Key symbols/configuration:** `NegativeDescriptorIndexing`, `DescriptorIndexingTest`, `OneOffDescriptorSet`, `OneOffDescriptorIndexingSet`, explicit `VkDescriptorBindingFlags` combinations (`UPDATE_AFTER_BIND`, `VARIABLE_DESCRIPTOR_COUNT`, `PARTIALLY_BOUND`), `m_errorMonitor->SetDesiredError(...)`.
- **Important scenarios covered:** update-after-bind misuse, non-identical binding flags across spillover writes, missing extension/feature gates, set/pool flag mismatch, variable descriptor count allocation and write overrun, dynamic binding incompatibility, pipeline layout mismatch for variable-count arrays.
- **Dependencies:** test framework wrappers (`vkt::*`, `vku::InitStructHelper`), shader compilation via `VkShaderObj`, pipeline helpers (`CreatePipelineHelper`, `CreateComputePipelineHelper`), Vulkan core + extension entrypoints.
- **Integration role:** Guards core validation behavior around descriptor indexing regressions; each test encodes expected failure semantics and VUID mapping.
- **Risks/fragility:** Highly VUID-string-coupled; spec/VUID renames or validation timing shifts (record-time vs submit/end-time) can break tests without functional regression.
- **Study notes:** Good reference for edge ordering: some invalid updates are intentionally detected at `vkEndCommandBuffer`/pipeline creation, not at `vkUpdateDescriptorSets`.

## `sources/graphics/vulkan-validation-layers/tests/unit/descriptor_indexing_positive.cpp`
- **Purpose:** Positive coverage ensuring legal descriptor indexing patterns do **not** emit validation errors.
- **Key symbols/configuration:** `PositiveDescriptorIndexing`, shared helper `DescriptorIndexingTest::ComputePipelineShaderTest`, feature-gated tests for `PARTIALLY_BOUND`, `UPDATE_AFTER_BIND`, `runtimeDescriptorArray`, non-uniform indexing feature bits, variable descriptor count allocation path.
- **Important scenarios covered:** partial binding with unused invalid descriptors, update-after-bind across command-buffer lifetime, nonuniform shader indexing forms, static access into partial arrays, valid variable-count compute dispatch, benign `VkDescriptorSetVariableDescriptorCountAllocateInfo` use when bit not set.
- **Dependencies:** same test harness stack as negative file; GLSL snippets rely on `GL_EXT_nonuniform_qualifier`; queue submission via sync2 in relevant tests.
- **Integration role:** Complements negative file to prevent over-validation/false positives for descriptor indexing.
- **Risks/fragility:** Success-only tests can silently miss regressions unless they exercise draw/dispatch paths; many depend on precise feature availability and API version gating.
- **Study notes:** `ComputePipelineShaderTest` centralizes minimal compute-pipeline bring-up; useful template when adding future positive nonuniform-indexing tests.

## `sources/graphics/vulkan-validation-layers/tests/unit/descriptors_positive.cpp`
- **Purpose:** Broad positive/regression suite for descriptor operations beyond indexing (copy/update semantics, mutable descriptors, immutable samplers, input attachments, host-only pools, aliasing layouts, maintenance extensions, acceleration structures, descriptor-set compatibility).
- **Key symbols/configuration:** `PositiveDescriptors`, heavy use of `OneOffDescriptorSet`, `vkt::DescriptorSetLayout/Pool/PipelineLayout`, `VkMutableDescriptorTypeCreateInfoEXT`, descriptor update templates, thread-based host-only update test, many issue-linked regressions.
- **Important scenarios covered:** copying non-updated/destroyed descriptors, layout destruction before set free, ignored unrelated union members in `VkWriteDescriptorSet`, immutable sampler binding compatibility, dynamic offset with inactive binding, mutable descriptor copy/write compatibility, input attachment and storage-image co-usage, maintenance4 lifetime relaxations, canonical layout-definition regressions, null/empty set binding cases.
- **Dependencies:** extensive extension surface (`MUTABLE_DESCRIPTOR_TYPE`, `ACCELERATION_STRUCTURE`, `MAINTENANCE_*`, `GRAPHICS_PIPELINE_LIBRARY`, `ROBUSTNESS2`, `TENSORS`, etc.), render pass/pipeline helpers, ray tracing test helpers.
- **Integration role:** Acts as regression firewall for descriptor-state tracking and compatibility logic in core validation, especially around historical crash/false-positive issues.
- **Risks/fragility:** Very large file with heterogeneous scope; failures can be environment/feature-dependent and hard to triage quickly. Some tests intentionally skip based on optional capabilities.
- **Study notes:** Treat as categorized cookbook: mutable descriptors, immutable samplers, lifetime semantics, and layout-definition canonicalization are recurring high-risk validator areas.

## `sources/graphics/vulkan-validation-layers/tests/unit/device_address.cpp`
- **Purpose:** Negative tests for device-address-backed command parameters, emphasizing lifetime/invalidation of buffers whose addresses are recorded into command buffers.
- **Key symbols/configuration:** `NegativeDeviceAddress`, commands using address ranges (`VkStridedDeviceAddressRangeKHR`, `VkDeviceAddressRangeKHR`), extensions/features `COPY_MEMORY_INDIRECT`, `DEVICE_ADDRESS_COMMANDS`, `DESCRIPTOR_HEAP`, `bufferDeviceAddress`, error target commonly `VUID-vkQueueSubmit-pCommandBuffers-00070` and `VUID-vkEndCommandBuffer-commandBuffer-00059`.
- **Important scenarios covered:** destroying one/all aliased buffers after recording, invalidation through shared memory/address aliasing, destroy-before-end-cmdbuffer, descriptor heap bind ranges partially/incorrectly backed, indirect and bind commands (`CmdCopyMemoryIndirectKHR`, `CmdBind*HeapEXT`, `CmdDrawIndirect2KHR`, `CmdBindIndexBuffer3KHR`, conditional rendering, transform feedback) with stale address resources.
- **Dependencies:** Vulkan 1.3 + extension commands, custom buffer constructors with device-address memory flags, physical-device property queries for descriptor heap alignment/reserved ranges.
- **Integration role:** Validates validator’s address-to-resource lifetime tracking across aliasing and multi-command use sites.
- **Risks/fragility:** Some tests assume possible equal device addresses across buffers bound to same memory; they contain skip branches, so coverage depends on driver/address behavior.
- **Study notes:** This file is a focused map of “recorded address must remain valid through execution” invariants; useful when debugging submit-time use-after-destroy reports.

