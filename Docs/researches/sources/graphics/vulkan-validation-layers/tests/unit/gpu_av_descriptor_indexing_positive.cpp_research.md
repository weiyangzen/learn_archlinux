# Research: sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_indexing_positive.cpp

Source group: `group-022129-880cc7f9aac6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_indexing_positive.cpp`

### Purpose
Positive (no-error) GPU-AV tests for descriptor indexing behavior in Vulkan Validation Layers.  
The file stresses valid-but-tricky binding/indexing patterns to prevent false positives, crashes, and state-tracking regressions in GPU-assisted validation instrumentation.

### Important symbols and configuration
- `GpuAVDescriptorIndexingTest::InitGpuVUDescriptorIndexing(bool safe_mode)`
- `PositiveGpuAVDescriptorIndexing` test fixture
- Core feature setup repeatedly used:
  - `maintenance4`, `shaderInt64`
  - `runtimeDescriptorArray`
  - `descriptorBindingPartiallyBound`
  - `descriptorBindingVariableDescriptorCount`
  - `descriptorBinding*UpdateAfterBind`
  - non-uniform indexing features
- Frequent extensions:
  - `VK_EXT_descriptor_indexing`
  - `VK_EXT_shader_object`
  - `VK_EXT_graphics_pipeline_library`
  - `VK_KHR_dynamic_rendering`
  - `VK_EXT_robustness2` (`nullDescriptor`)
  - cooperative matrix + memory model extensions
- Helper primitives:
  - `OneOffDescriptorSet`, `OneOffDescriptorIndexingSet`
  - `CreateComputePipelineHelper`, `CreatePipelineHelper`, `vkt::SimpleGPL`
  - `VkShaderObj` with GLSL and SPIR-V asm paths

### Dependencies
- Vulkan core + descriptor indexing ecosystem
- Test framework/util layers:
  - `layer_validation_tests.h`
  - `pipeline_helper.h`
  - `descriptor_helper.h`
  - `cooperative_matrix_helper.h`
- Relies on device feature/extension gating (`AddRequiredFeature`, `AddRequiredExtensions`, `RETURN_IF_SKIP`).

### Integration role
This file is a regression shield for GPU-AV descriptor instrumentation:
- Valid descriptor array indexing (GLSL/HLSL/SPIR-V asm, runtime arrays, specialization constants).
- Mixed descriptor types and shared bindings across sets.
- Pipeline-layout compatibility transitions (subset/superset) across:
  - classic graphics/compute pipelines
  - graphics pipeline library
  - shader objects + dynamic rendering
- Update-after-bind, partially-bound, variable descriptor count, rebinding/re-record/resubmit flows.
- Advanced operations with indexed descriptors:
  - `texelFetch`, storage image, image/buffer atomics
  - cooperative matrix loads/stores through descriptor arrays

### Risks and edge cases covered
- False errors when switching between compatible pipeline layouts with different set counts.
- Incorrect tracking after descriptor rebinding, deferred updates, or command buffer re-record/re-submit.
- Binding resolution mistakes when multiple resources share binding numbers across descriptor sets.
- Runtime array and partially bound descriptors being misinterpreted as invalid accesses.
- Shader-object/GPL-specific descriptor state restore issues.
- Robustness/null-descriptor specialization constant paths.
- Historical regressions linked in tests (`#7737`, `#8377`, `#10079`, TODO `#7932`).

### Study notes
- This is mostly a **state-tracking correctness** suite, not numeric output verification.
- Many tests intentionally bind “bad/unused” sets transiently, then bind valid sets before dispatch/draw to verify GPU-AV final bound-state logic.
- SPIR-V asm tests are important for front-end-independent coverage (HLSL-style/resource-model edge cases).
- Cooperative-matrix tests indicate GPU-AV descriptor indexing must compose with newer SPIR-V capabilities and memory model semantics.

