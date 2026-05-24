# Research: sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_class_texel_buffer_positive.cpp

Source group: `group-022127-1bc427ad1aa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_class_texel_buffer.cpp`

- **Purpose**
  - Negative GPU-AV coverage for texel-buffer descriptor class bounds checking.
  - Verifies that out-of-bounds texel access is detected for `texelFetch`, `imageLoad`, and `imageStore` across compute, graphics pipeline library (GPL), and independent-set layouts.

- **Important symbols / configuration**
  - Test fixture: `NegativeGpuAVDescriptorClassTexelBuffer : GpuAVTest`.
  - Core error expectation: `"UNASSIGNED-Descriptor Texel Buffer texel out of bounds"`.
  - Key feature gates:
    - `graphicsPipelineLibrary` + `VK_EXT_graphics_pipeline_library`
    - `vertexPipelineStoresAndAtomics` / `fragmentStoresAndAtomics` for stage-side writes
    - Vulkan 1.2 target in compute cases
  - Descriptor types under test:
    - `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`
    - `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`
  - Independent-set path uses `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`.

- **Dependencies**
  - Test harness/framework headers: `layer_validation_tests.h`, `pipeline_helper.h`, `descriptor_helper.h`.
  - Helper wrappers: `vkt::Buffer`, `vkt::BufferView`, `OneOffDescriptorSet`, `CreateComputePipelineHelper`, `vkt::SimpleGPL`.
  - Vulkan command flow via `vk::Cmd*` wrappers and `m_errorMonitor`.

- **Integration role**
  - Ensures GPU-assisted validation instrumentation catches descriptor-heap/texel index OOB in multiple pipeline construction modes.
  - Guards against regressions in descriptor classification and shader-instruction handling (`texelFetch` vs image ops).

- **Risks / edge concerns**
  - Error-count assumptions (`SetDesiredError(..., 3)`) can be brittle if instrumentation behavior changes.
  - Some tests define extra shader bindings not populated for execution path; currently harmless but can confuse future maintainers.
  - Coverage is mostly fixed-index OOB; less stress on dynamic indexing patterns.

- **Study notes**
  - Good comparison set with the positive counterpart for expected-no-error behavior.
  - Independent-set GPL tests are especially relevant for modern pipeline modularity regressions.

---

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_class_texel_buffer_positive.cpp`

- **Purpose**
  - Positive GPU-AV coverage for legal texel-buffer operations and robustness interactions.
  - Confirms no false positives for in-bounds `texelFetch`/`imageLoad`/`imageStore`, atomic image ops, descriptor-buffer path, and dead-code OOB paths.

- **Important symbols / configuration**
  - Fixture: `PositiveGpuAVDescriptorClassTexelBuffer : GpuAVTest`.
  - Feature/extension heavy tests:
    - `VK_EXT_shader_atomic_float` + `shaderImageFloat32Atomics`
    - `VK_EXT_descriptor_buffer`, `bufferDeviceAddress`, partially-bound descriptors
    - `robustBufferAccess` case expecting suppressed OOB failure behavior
  - Atomic tests check format capability:
    - `FormatFeaturesBuffer(VK_FORMAT_R32_SFLOAT) & VK_FORMAT_FEATURE_STORAGE_IMAGE_ATOMIC_BIT`.

- **Dependencies**
  - Same unit-test framework/helpers as negative file.
  - Descriptor-buffer path additionally uses:
    - `vkt::DescriptorSetLayout`, `vk::GetDescriptorEXT`
    - `CmdBindDescriptorBuffersEXT`, `CmdSetDescriptorBufferOffsetsEXT`.

- **Integration role**
  - Balances negative suite: validates GPU-AV does not over-report on legal operations.
  - Covers newer descriptor model (`EXT_descriptor_buffer`) to prevent regressions there.

- **Risks / edge concerns**
  - Hardware capability variability (atomic texel buffer support) leads to conditional skips; may reduce coverage on CI subsets.
  - “Dead branch invalid access” test assumes no speculative/instrumented false trigger; sensitive to compiler/instrumentation behavior changes.
  - Robustness semantics can differ by feature combinations; test intent should stay aligned with layer policy.

- **Study notes**
  - Useful reference for required extension/feature matrix when adding future texel-buffer tests.
  - Descriptor-buffer atomic test is key for modern bindless-like workflows.

---

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_heap.cpp`

- **Purpose**
  - Implements descriptor-heap helper methods plus negative tests for GPU-AV behavior with `VK_EXT_descriptor_heap`.
  - Focuses on illegal index/indirect-dispatch scenarios and heap binding order/state variations.

- **Important symbols / configuration**
  - Helper methods on `GpuAVDescriptorHeap`:
    - `CreateResourceHeap`, `CreateSamplerHeap`
    - `BindResourceHeap`, `BindSamplerHeap`
    - `AlignResource`, `AlignSampler`
  - Heap creation uses:
    - `VK_BUFFER_USAGE_2_DESCRIPTOR_HEAP_BIT_EXT`
    - `VK_BUFFER_USAGE_2_SHADER_DEVICE_ADDRESS_BIT`
    - `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT`
  - Negative fixture: `NegativeGpuAVDescriptorHeap`.
  - Key VUID checks:
    - Vertex index bounds: `VUID-vkCmdDrawIndexedIndirect-None-02721`
    - Robust index buffer case: `...robustBufferAccess2-08798`
    - Dispatch indirect bounds: `x-00417`, `y-00418`, `z-00419`
  - Pipeline/shader-object paths both exercised with descriptor-heap flags.

- **Dependencies**
  - Framework helpers plus `buffer_helper.h`, `math_utils.h`.
  - Descriptor mapping APIs:
    - `VkShaderDescriptorSetAndBindingMappingInfoEXT`
    - `VkDescriptorSetAndBindingMappingEXT`
    - `vk::WriteResourceDescriptorsEXT`, `vk::CmdBind*HeapEXT`
  - Device profile layer hooks used in dispatch-limit test.

- **Integration role**
  - Stress-tests GPU-AV correctness when descriptor heaps are missing, rebound, bound before/after pipeline, sampler-only bound, or custom mapped.
  - Ensures validation behavior is stable across classic pipeline and `VK_EXT_shader_object` dynamic-rendering flow.

- **Risks / edge concerns**
  - Many tests intentionally rely on undefined/invalid draw data (`666`, `42` indices); expected failures can be driver-sensitive.
  - External dependency on device profile layer can skip/flake in some environments.
  - Binding-order tests encode nuanced command-state expectations; easy to break if command tracking changes.

- **Study notes**
  - Helper methods here define canonical heap sizing/alignment usage for other tests.
  - `MappingsUsed` is the most representative test for real descriptor-heap mapping complexity.

---

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_heap_positive.cpp`

- **Purpose**
  - Positive suite for descriptor-heap workflows: valid resource/sampler heap use, pointer-offset addressing, push-address mapping, and robustness-forced null-descriptor scenarios.
  - Also defines `GpuAVDescriptorHeap::InitGpuAVDescriptorHeap(...)` common init path.

- **Important symbols / configuration**
  - Fixture: `PositiveGpuAVDescriptorHeap : GpuAVDescriptorHeap`.
  - Init path enables Vulkan 1.3 + `VK_EXT_descriptor_heap`, `bufferDeviceAddress`, `descriptorHeap`.
  - Shader-side usage emphasizes `GL_EXT_descriptor_heap` and mapping sources:
    - constant offset, push index, push address, heap data.
  - Tests cover:
    - Resource heap only
    - Resource + sampler heap
    - Multiple command buffers
    - Graphics push-data addressing
    - Force-null-descriptor with layer setting `gpuav_force_on_robustness`.

- **Dependencies**
  - Framework + `math_utils.h` + local `test_framework.h`.
  - Descriptor heap host-write APIs:
    - `vk::WriteResourceDescriptorsEXT`, `vk::WriteSamplerDescriptorsEXT`
    - `vk::CmdPushDataEXT`, heap bind commands.

- **Integration role**
  - Confirms non-error baseline for advanced descriptor-heap binding/mapping modes.
  - Serves as regression guard against GPU-AV false positives in pointer-like descriptor access patterns.

- **Risks / edge concerns**
  - `ForceNullDescriptor` explicitly notes known Lavapipe crash risk and non-support.
  - Complex mapping setups are hard to reason about; subtle offset/alignment mistakes can silently invalidate intent.
  - Some tests depend on precise heap property values (`heap_props.*Alignment/Size/ReservedRange`), so platform variance matters.

- **Study notes**
  - Good template for writing descriptor-heap tests that avoid descriptor sets/layouts (`layout = VK_NULL_HANDLE`).
  - `PushAddress` and `ForceNullDescriptor` are the best references for uncommon mapping-source modes.

