# Research: sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_indexing.cpp

Source group: `group-022128-bde9edd1f09b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_indexing.cpp`

**Purpose**
- Negative test suite for GPU-Assisted Validation (GPU-AV) descriptor indexing behavior.
- Verifies runtime detection of descriptor misuse across graphics and compute paths, especially:
  - Out-of-bounds descriptor index access (`...-10068`)
  - Access to uninitialized descriptors (`...-08114`)
  - Access to destroyed resources still referenced by descriptors.

**Important symbols and configuration**
- Test fixture: `NegativeGpuAVDescriptorIndexing : GpuAVDescriptorIndexingTest`.
- Core setup helpers: `InitGpuVUDescriptorIndexing()`, `InitGpuAvFramework()`, `InitState()`, `InitRenderTarget()`.
- Descriptor helpers:
  - `OneOffDescriptorSet` for standard descriptor sets.
  - `OneOffDescriptorIndexingSet` for bindless/indexing flags (`PARTIALLY_BOUND`, `UPDATE_AFTER_BIND`, `VARIABLE_DESCRIPTOR_COUNT`).
- Validation assertion mechanism:
  - `m_errorMonitor->SetDesiredError(...)`, `SetDesiredErrorRegex(...)`, `SetDesiredFailureMsg(...)`, `SetAllowedFailureMsg(...)`.
- Common VUID/message targets:
  - `VUID-*-None-10068` for OOB descriptor indexing.
  - `VUID-*-None-08114` for uninitialized descriptor use.
- Stress knob:
  - Layer setting `gpuav_max_indices_count` tested with large dispatch counts (17k and near 64k limit).

**Dependencies**
- Vulkan core + many optional features/extensions, gated per test:
  - Descriptor indexing and update-after-bind features.
  - Runtime descriptor arrays and variable descriptor count.
  - Push descriptors and descriptor templates.
  - Graphics pipeline library.
  - Cooperative matrix + Vulkan memory model.
  - Atomic storage image format support checks.
- Framework types: `vkt::Buffer/Image/ImageView/Sampler/PipelineLayout/CommandBuffer`, `CreatePipelineHelper`, `CreateComputePipelineHelper`, `VkShaderObj`.
- Shader frontends covered: GLSL, SPIR-V assembly, HLSL-style SPIR-V assembly, Slang.

**Integration role**
- Acts as regression coverage for GPU-AV instrumentation and runtime descriptor-state tracking.
- Exercises many execution contexts:
  - Shader stages: vertex/fragment/geometry/tessellation/compute.
  - Command patterns: multiple command buffers, rerecord, resubmit, mixed graphics+compute in one command buffer.
  - Resource/state patterns: partially bound sets, runtime arrays, variable count shrink at allocation, update-after-bind updates after recording, resource destruction before submit.

**Risks and fragility points**
- Platform-dependent invocation counts can vary (explicit Windows Arm allowance in geometry test).
- Many checks depend on exact validation text/VUID matching; message wording changes can break tests.
- Feature-heavy cases can be skipped on unsupported devices, reducing effective coverage in some CI environments.
- High-iteration tests (`SetMaxIndicesCount*`) are expensive and can impact runtime/stability on slower targets.
- Some tests intentionally rely on subtle descriptor semantics (bindless + object-lifetime behavior), so behavior shifts in layer internals may require expectation updates.

**Study notes**
- This file is effectively a matrix of descriptor-indexing failure modes, not just simple OOB checks.
- Key conceptual split:
  - `10068`: index exceeds valid descriptor array bounds.
  - `08114`: index is in range but descriptor slot is not initialized (or effectively invalid).
- Good references for tricky semantics:
  - Variable descriptor count allocate/shrink behavior.
  - Update-after-bind correctness versus late descriptor updates.
  - Lifetime checks for destroyed images/samplers with bindless descriptors.
  - Non-GLSL frontends (SPIR-V ASM, Slang) to validate instrumentation robustness beyond typical GLSL compilation paths.

