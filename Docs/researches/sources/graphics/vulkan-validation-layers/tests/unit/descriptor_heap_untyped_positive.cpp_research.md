# Research: sources/graphics/vulkan-validation-layers/tests/unit/descriptor_heap_untyped_positive.cpp

Source group: `group-022116-5f23d51c1ae6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/descriptor_heap_positive.cpp`

### Purpose
Positive coverage for `VK_EXT_descriptor_heap` in typed descriptor workflows. It validates that many legal binding/mapping patterns compile and execute without validation errors.

### Important symbols/configuration
- Fixture: `PositiveDescriptorHeap : DescriptorHeapTest`
- Setup helper: `DescriptorHeapTest::InitBasicDescriptorHeap()`
  - Requires `VK_EXT_descriptor_heap`, `bufferDeviceAddress`, `descriptorHeap`
  - Targets Vulkan 1.3 by default (some tests raise to 1.4 or add extra extensions)
  - Pulls `heap_props` (+ tensor-related chained props)
- Core APIs exercised:
  - `vk::WriteResourceDescriptorsEXT`, `vk::WriteSamplerDescriptorsEXT`
  - `vk::CmdBindResourceHeapEXT`, `vk::CmdBindSamplerHeapEXT`, `vk::CmdPushDataEXT`
  - Pipeline/shader flagging with `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`
- Mapping modes covered:
  - Constant offset, push index, indirect index, indirect index array
  - Push data/address/indirect address/resource heap data sources
  - Resource masks and mixed resource types

### Dependencies
- Test framework wrappers: `vkt::Buffer/Image/Sampler/Tensor/CommandBuffer`, pipeline helpers, shader helpers
- Extension-specific shader mapping structures (`VkShaderDescriptorSetAndBindingMappingInfoEXT`, `VkDescriptorSetAndBindingMappingEXT`)
- Optional feature branches: robustness2/nullDescriptor, nested command buffers, shader object, ycbcr conversion, ARM tensors, NV partitioned AS

### Integration role
- Acts as the “known-good” counterpart to negative tests: proves the validation layer permits advanced descriptor-heap usage patterns.
- Regression coverage for previously reported issues (e.g., linked GitHub issue comments).
- Broad cross-feature integration surface (graphics/compute, secondary CB inheritance, push-data, dynamic indexing semantics).

### Risks
- High complexity and breadth: failures can be hard to localize.
- Many tests skip on missing feature/property support, reducing effective coverage on some platforms.
- Runtime-value checks are gated by `!IsPlatformMockICD()`, so mock runs mostly validate API legality, not data-path correctness.
- One suspicious pattern worth re-checking: `EmbeddedSamplerNoBoundHeap` calls `m_errorMonitor->VerifyFound()` without an obvious preceding `SetDesiredError` in this snippet.

### Study notes
- Good reference for descriptor-heap mapping semantics and alignment handling.
- The `DescriptorIndexing`, `ResourceMask`, and YCbCr/shader-object tests are especially useful for understanding non-trivial binding resolution paths.
- Secondary-command-buffer inheritance tests clarify how heap bind info propagates/reset behavior.


## `sources/graphics/vulkan-validation-layers/tests/unit/descriptor_heap_untyped.cpp`

### Purpose
Negative tests for untyped descriptor heap usage (`VK_KHR_shader_untyped_pointers` + descriptor heap), ensuring validation emits expected VUIDs for incorrect setup/binding/SPIR-V layout rules.

### Important symbols/configuration
- Fixture: `NegativeDescriptorHeapUntyped : DescriptorHeapTest`
- Common init: `InitUntypedDescriptorHeap()` (defined in positive untyped file)
- Key failures validated:
  - Non-null pipeline layout where heap shaders require null layout path (`VUID-VkComputePipelineCreateInfo-layout-07988`)
  - Missing resource/sampler heap binds at dispatch/draw (`VUID-...-11308`)
  - Secondary command buffer inheritance/bind mismatches (`VUID-vkCmdExecuteCommands-commandBuffer-11474`)
  - Misaligned `Offset`/`OffsetIdEXT` for buffer/image/sampler descriptor alignment (`VUID-RuntimeSpirv-...-11476/11477/11478`)

### Dependencies
- Same helper infrastructure as typed tests
- Heavy use of SPIR-V assembly shaders to trigger precise structural violations
- Validation message plumbing via `m_errorMonitor->SetDesiredError(...)`

### Integration role
- Defines guardrails for untyped pointer + descriptor heap feature set.
- Complements positive-untyped tests by locking in expected diagnostics for invalid inheritance, missing binds, and malformed offset metadata.

### Risks
- VUID strings are brittle against spec/layer message changes.
- SPIR-V-assembly-heavy tests are harder to maintain/read than GLSL-based tests.
- Skip behavior on unsupported features may hide regressions in CI environments lacking required capabilities.

### Study notes
- Best file for understanding *what must fail* in untyped descriptor heap mode.
- Offset/alignment tests are useful when implementing validator logic tied to runtime descriptor alignment properties.


## `sources/graphics/vulkan-validation-layers/tests/unit/descriptor_heap_untyped_positive.cpp`

### Purpose
Positive coverage for untyped-pointer descriptor heap workflows: legal SPIR-V/GLSL patterns, legal heap indexing/offset/stride forms, and correct execution for compute/graphics/secondary command buffers.

### Important symbols/configuration
- Fixture: `PositiveDescriptorHeapUntyped : DescriptorHeapTest`
- Setup helper definition: `DescriptorHeapTest::InitUntypedDescriptorHeap()`
  - Requires `VK_EXT_descriptor_heap`, `VK_KHR_shader_untyped_pointers`
  - Features: `shaderUntypedPointers`, `bufferDeviceAddress`, `descriptorHeap`
- Coverage themes:
  - Basic untyped buffer write/readback
  - Image+sampler heap usage and storage-image access
  - Secondary CB inheritance for compute and graphics
  - SPIR-V `ArrayStrideIdEXT`, `OffsetIdEXT`, spec-constant-derived strides/offsets
  - Hardcoded struct offsets and single-element (non-array) heap access form
- Uses `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT` and null pipeline layout in heap pipeline paths.

### Dependencies
- Vulkan test wrappers/helpers and shader tooling (GLSL + SPIR-V ASM)
- Device properties from `heap_props` for descriptor size/alignment-dependent logic
- Optional Vulkan 1.4 path for `ArrayStrideIdEXT` test variant

### Integration role
- Establishes valid untyped descriptor-heap behavior baseline so negative tests can be interpreted confidently.
- Exercises real execution paths (not just pipeline creation), including memory result checks when not on mock ICD.

### Risks
- Descriptor-size/alignment assumptions can be platform-sensitive (some tests explicitly skip on mismatch, e.g., hardcoded `bufferDescriptorSize == 64`).
- ASM-heavy tests require careful updates if SPIR-V capabilities/decorations evolve.

### Study notes
- Start here to learn legal untyped heap SPIR-V patterns before reading the negative counterpart.
- `HardcodedOffsetIntoStruct`, `StrideByTwoSpecConstantOp`, and `OffsetId*` tests are the key examples for struct/array layout semantics in untyped heap access.

