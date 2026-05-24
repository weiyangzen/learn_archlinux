# Research: sources/graphics/vulkan-validation-layers/tests/unit/descriptor_heap.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/tests/unit/descriptor_heap.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/descriptor_heap.cpp/chunk-e3964674dd62-00001-of-00002_research.md` |
| 2 | 262144-287833 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/descriptor_heap.cpp/chunk-e3964674dd62-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e3964674dd62-00001-of-00002`

## `sources/graphics/vulkan-validation-layers/tests/unit/descriptor_heap.cpp` (Chunk 1/2)

### Purpose
- Negative validation test suite for descriptor-heap functionality, centered on `VK_EXT_descriptor_heap`.
- Verifies that Vulkan Validation Layers emit expected VUIDs for invalid descriptor heap usage across command recording, descriptor writes, shader/pipeline mapping, push data, and related extension interactions.

### Important symbols and configuration
- Core fixture helpers:
  - `DescriptorHeapTest::CreateResourceHeap`, `CreateSamplerHeap`, `BindResourceHeap`, `BindSamplerHeap`
  - `AlignedAppend`, `AlignResource`, `AlignSampler`
- Key property structs used throughout:
  - `heap_props` (descriptor sizes/alignments, reserved ranges, max sizes, push-data limits, embedded sampler limits)
  - `tensor_heap_props` for `VK_DESCRIPTOR_TYPE_TENSOR_ARM`
- Common setup gates:
  - `InitBasicDescriptorHeap()` and feature/extension gating via `AddRequiredFeature(...)`, `AddRequiredExtensions(...)`, `SetTargetApiVersion(...)`
- Heavy use of expected-error matching:
  - `m_errorMonitor->SetDesiredError("VUID-...")`
- Mapping and shader/pipeline controls:
  - `VkDescriptorSetAndBindingMappingEXT`, `VkShaderDescriptorSetAndBindingMappingInfoEXT`
  - `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`
  - `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`
  - `MakeSetAndBindingMapping(...)`

### Dependencies
- Test framework and helpers:
  - `layer_validation_tests.h`, `pipeline_helper.h`, `shader_object_helper.h`
- Utility/math and Vulkan struct init helpers:
  - `utils/math_utils.h`, `vulkan/utility/vk_struct_helper.hpp`
- Wrapper types and APIs:
  - `vkt::Buffer`, `vkt::Image`, `vkt::Shader`, `vkt::CommandBuffer`, `vkt::DeviceMemory`
  - `vk::WriteResourceDescriptorsEXT`, `vk::WriteSamplerDescriptorsEXT`, `vk::CmdBind*HeapEXT`, etc.
- Optional compiler/tooling paths:
  - GLSL and Slang shader compilation (`CheckSlangSupport()` branches)

### Integration role
- Acts as conformance/coverage guardrail for descriptor-heap validation logic.
- Exercises cross-feature interactions with:
  - shader object, DGC, ray tracing, YCbCr, custom border color, fragment density map, tensor descriptors, image 2D view-of-3D, null descriptors, capture-replay.
- Ensures both stateless and core/object-tracker validation paths are hit (many tests explicitly target each path).

### Risks and fragility points
- High environment sensitivity:
  - Many tests are conditional on physical device limits/properties and extension support; skip behavior can hide regressions on some platforms.
- VUID churn risk:
  - Tests hard-code many VUID strings; spec or layer message changes can cause noisy failures.
- Runtime/perf pressure:
  - Sampler-allocation and embedded-sampler limit tests can be slow/heavy (some restricted to MockICD).
- Memory-lifetime edge cases:
  - Intentional `Memory().Destroy()` and oversized ranges validate safety checks but can be brittle if helper semantics change.
- This chunk ends mid-test (`UnboundResourceHeap`), so final flow and any subsequent sections are not visible yet.

### Study notes
- Good way to understand descriptor-heap validation surface is to group tests by theme:
  - descriptor write parameter validation
  - heap bind range/alignment/inheritance
  - shader mapping source semantics
  - push data coverage/completeness
  - feature-crossing constraints (YCbCr, embedded samplers, 3D image views, capture replay)
- For follow-up, inspect chunk 2 for:
  - completion of `UnboundResourceHeap`
  - any positive/behavioral tests and cleanup patterns
  - additional VUID families not visible in this half.

### Chunk 2: `chunk-e3964674dd62-00002-of-00002`

## `sources/graphics/vulkan-validation-layers/tests/unit/descriptor_heap.cpp` (chunk `e3964674dd62` 00002/00002)

### Purpose
This chunk is a negative-test suite segment for Vulkan descriptor heap validation. It verifies that invalid descriptor-heap, descriptor-buffer, push-descriptor, image descriptor, push-data, and descriptor-indexing usage paths trigger expected validation errors (mostly specific VUIDs).

### Important symbols / configuration
- Test fixture: `TEST_F(NegativeDescriptorHeap, ...)` cases.
- Core setup helpers:
  - `InitBasicDescriptorHeap()`, `CreateResourceHeap(...)`, `BindResourceHeap()`.
  - `VkPipelineCreateFlags2CreateInfoKHR.flags = VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`.
  - `VkShaderDescriptorSetAndBindingMappingInfoEXT` + `VkDescriptorSetAndBindingMappingEXT` for shader binding remap sources.
- Descriptor mapping sources exercised:
  - `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_CONSTANT_OFFSET_EXT`
  - `...RESOURCE_HEAP_DATA_EXT`
  - `...PUSH_DATA_EXT`
  - `...PUSH_ADDRESS_EXT`
  - `...INDIRECT_ADDRESS_EXT`
- API/feature gates:
  - `VK_KHR_PUSH_DESCRIPTOR_EXTENSION_NAME`
  - `VK_EXT_DESCRIPTOR_BUFFER_EXTENSION_NAME`
  - `vkt::Feature::descriptorBuffer`
  - `vkt::Feature::runtimeDescriptorArray`
  - Vulkan 1.3 target in indexing tests.
- Validation expectations include:
  - `VUID-vkCmdDispatch-None-11308`
  - `VUID-vkCmdPushDescriptorSet-commandBuffer-11295`
  - `VUID-VkImageDescriptorInfoEXT-layout-11219`
  - `VUID-VkImageDescriptorInfoEXT-layout-11221`
  - `VUID-vkCmdDraw-None-08601`
  - `VUID-RuntimeSpirv-DescriptorSet-11385`
  - plus message-based expectation `"but it is an array"` and unassigned UBO/SSBO size checks.

### Dependencies
- Vulkan test harness wrappers (`vkt::Buffer`, `vkt::Image`, `vkt::PipelineLayout`, command buffer wrappers, shader helpers).
- Validation error monitor (`m_errorMonitor->SetDesiredError/VerifyFound`).
- Extension entry points like `vk::WriteResourceDescriptorsEXT`, `vk::CmdBindDescriptorBuffersEXT`, `vk::CmdPushDataEXT`, `vk::CmdPushDescriptorSetKHR`.

### Integration role
This chunk provides conformance-style regression coverage for descriptor heap validation rules, especially around:
- state invalidation interactions (heap binding vs descriptor buffer binding),
- forbidden command usage in secondary CB inheritance context,
- descriptor content legality (image layout/aspect),
- incompatibility of descriptor indexing arrays with certain mapping sources,
- max buffer range enforcement in descriptor writes.

### Risks / fragility
- Some checks rely on exact validation text (`"but it is an array"`), which is brittle to wording changes.
- A known spec/validation ambiguity is documented by linked Khronos issue note in indexing tests.
- `MaxBufferRange` is MockICD-only, so real-driver regressions for that path may be under-covered.
- High dependence on extension/feature availability can reduce runtime coverage on limited platforms.

### Study notes
- The indexing tests are structurally duplicated across mapping sources; this likely reflects systematic matrix coverage.
- `DescriptorBufferInvalidatingHeap` demonstrates an important rule: binding descriptor buffers can invalidate prior heap assumptions before dispatch.
- Image descriptor tests isolate two distinct validity axes: allowed layout and matching aspect/layout semantics for depth/stencil formats.
