# Research: sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_post_process_positive.cpp

Source group: `group-022130-c92a839dc8cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_post_process.cpp`

**Purpose**
- Negative test suite for GPU-AV descriptor post-processing paths: verifies that runtime descriptor usage mismatches are detected at submit/draw/dispatch time, especially when static pipeline validation is insufficient.
- Focuses on descriptor/image/sampler compatibility, aliasing, update-after-bind behavior, and complex pipeline execution modes.

**Important symbols and configuration**
- Test fixture: `NegativeGpuAVDescriptorPostProcess : GpuAVTest`.
- Common setup primitives: `InitGpuAvFramework()`, `InitState()`, `InitRenderTarget()` / `InitDynamicRenderTarget()`, `m_errorMonitor->SetDesiredError(...)`.
- Descriptor helpers: `OneOffDescriptorSet`, `OneOffDescriptorIndexingSet`, `vkt::PipelineLayout`.
- Pipeline modes explicitly exercised:
  - Classic graphics/compute pipelines (`CreatePipelineHelper`, `CreateComputePipelineHelper`)
  - Shader objects (`VK_EXT_shader_object`, `CmdBindShadersEXT`)
  - Graphics Pipeline Library (`VK_EXT_graphics_pipeline_library`)
  - Inline shader modules (`VK_KHR_maintenance5` with `VkShaderModuleCreateInfo` in stage pNext)
- Layer setting toggles used to isolate post-process behavior:
  - `gpuav_descriptor_checks = false`
  - `gpuav_buffer_address_oob = false`
  - `gpuav_vertex_attribute_fetch_oob = false`

**Dependencies**
- Vulkan extensions/features heavily gated per test:
  - Descriptor indexing (`VK_EXT_descriptor_indexing`, runtime arrays, partially bound, update-after-bind)
  - Dynamic rendering, shader objects, maintenance5, protected memory, external fences, slang support, atomic float features.
- Internal framework utilities from `layer_validation_tests.h`, `pipeline_helper.h`, `descriptor_helper.h`, and sync/external memory helpers.

**Integration role**
- Acts as regression coverage for GPU-AV’s post-processing map from runtime shader access back to descriptor metadata.
- Verifies behavior across command buffer boundaries, multiple submissions, rebinding patterns, aliased descriptor declarations, and advanced pipeline-linking scenarios.
- Contains explicit bug regression references (`#7677`, `#8922`, `#9553`, `#9741`, `#11205`-adjacent patterns), and disabled tests that document current limitations.

**Risks / fragile areas exposed**
- Known limitations documented via disabled tests:
  - Shared sampler OpVariable tracking with separate image/sampler paths.
  - Stage disambiguation and variable ID collisions.
  - Multiple draw/dispatch error overwrite behavior (“last draw wins”).
- Potentially brittle surfaces:
  - Descriptor aliasing across types (`sampler2D`/`sampler3D`, `texture2D`/`texture2DMS`, depth-vs-regular samplers).
  - Runtime array indexing + nonuniform access + partially bound descriptors.
  - Debug label stack handling across command buffers/submits.
  - Imported fence synchronization path preserving GPU-AV reporting.
- Typo pattern in several test names (`PostProcesingOnly`) may hinder grep/discoverability.

**Study notes**
- Most recurring expected VUIDs:
  - `viewType-07752`, `format-07753`, `samples-08725/08726`, `None-08611`, `None-06479`, protected command buffer `02707`.
- Good map of “same logical misuse” validated through multiple frontends (GLSL, SPIR-V asm, Slang, shader objects, GPL, inline shaders).
- File is a primary reference for understanding how GPU-AV post-process complements (not replaces) compile-time/static checks.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_post_process_positive.cpp`

**Purpose**
- Positive companion suite: ensures GPU-AV post-processing does **not** emit false positives for legal descriptor aliasing/access patterns and safe control/data-flow cases.
- Balances negative coverage by testing same patterns in valid permutations.

**Important symbols and configuration**
- Test fixture: `PositiveGpuAVDescriptorPostProcess : GpuAVDescriptorIndexingTest`.
- Uses both `InitGpuVUDescriptorIndexing()` and `InitGpuAvFramework()` depending on scenario.
- Repeats many negative themes with corrected data/layout:
  - Protected resource present but unaccessed.
  - Alias bindings for sampled-image type families.
  - Multisample/non-multisample aliasing in safe branches / separate descriptor sets / separate dispatches.
  - Runtime arrays with correct indexing and formats.
  - Slang/HLSL/SPIR-V ASM inputs for language/toolchain parity.
- No `SetDesiredError` in success paths; completion without validation errors is the assertion.

**Dependencies**
- Same core framework helpers as negative file.
- Descriptor indexing features are central (`runtimeDescriptorArray`, `descriptorBindingPartiallyBound`, nonuniform indexing features).
- Optional language support checks (`CheckSlangSupport()`), and extension/feature gating for derivative/advanced shader behavior.

**Integration role**
- Guards against over-instrumentation and incorrect post-process correlation logic.
- Provides regression proof that fixes for negative cases did not break valid aliasing workflows.
- Especially important for production shaders using bindless/resource aliasing patterns generated by HLSL/Slang toolchains.

**Risks / fragile areas exposed**
- Positive tests implicitly depend on optimizer/control-flow behavior (e.g., unreachable multisample path) and post-dominator logic.
- `DISABLED_VariableIdClash` confirms unresolved stage/ID-collision edge case remains sensitive.
- Aliasing tests rely on exact descriptor layout/update semantics; refactors in helper classes may unintentionally alter coverage intent.

**Study notes**
- Compare directly against negative equivalents to understand the validity boundary (same structure, changed resource assignments/index values/control flow).
- The `BranchConditonalPostDominate` test is key for instrumentation-quality reasoning (avoid redundant instrumentation while preserving correctness).
- Good reference when triaging suspected false positives in descriptor aliasing pipelines.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_index_buffer.cpp`

**Purpose**
- Focused negative tests for GPU-AV index-buffer out-of-bounds detection during indirect indexed draws.

**Important symbols and configuration**
- Fixture: `NegativeGpuAVIndexBuffer : GpuAVTest`.
- Tests:
  - `IndexBufferOOB`: single `VkDrawIndexedIndirectCommand` with `firstIndex=1`, `indexCount=3` against 3-element index buffer (OOB on index 4).
  - `IndexBufferOOB2`: large indirect array (`4097` draws) with error only in last command to verify full dispatch coverage.
- Error expectation uses regex on:
  - `VUID-VkDrawIndexedIndirectCommand-robustBufferAccess2-08798`
  - Includes command index context (`VkDrawIndexedIndirectCommand[4096]`) in second test.

**Dependencies**
- Requires GPU-AV framework and render target setup.
- Extensions/features:
  - `VK_KHR_get_physical_device_properties2`
  - `VK_KHR_draw_indirect_count` + `multiDrawIndirect` for large-indirect path.
- Helpers: `vkt::IndirectBuffer`, `vkt::IndexBuffer`, pipeline helper.

**Integration role**
- Validates GPU-AV’s indirect draw decoding and bounds-check instrumentation scaling.
- Second test is specifically a guard against under-sized validation dispatch/workgroup calculations that might skip tail commands.

**Risks / fragile areas exposed**
- Large draw-count tests can be sensitive to internal batching/dispatch-size calculations.
- Regex-coupled expected messages may break with logging format changes even if validation behavior is correct.

**Study notes**
- This file is narrowly scoped but high-value for regression in indirect indexed draw validation.
- Useful baseline when modifying GPU-AV kernels or command expansion logic for indexed indirect draws.

