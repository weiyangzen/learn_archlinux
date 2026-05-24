# Research: sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_ray_hit_object_positive.cpp

Source group: `group-022132-82679c3672ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_positive.cpp`
- **Purpose:** Broad positive/regression suite for GPU-AV (GPU-assisted validation), checking that instrumentation, descriptor reservation, pipeline recovery, push constants, ray/descriptor edge cases, and newer Vulkan features work without false errors/crashes.
- **Important symbols/configuration:**  
  - `GpuAVTest::GetGpuAvValidationFeatures()` enables `VK_VALIDATION_FEATURE_ENABLE_GPU_ASSISTED_EXT` and reserve-slot mode; optionally disables core/thread checks via `m_gpuav_disable_core`.  
  - `GpuAVTest::InitGpuAvFramework(...)` wires layer settings like `gpuav_safe_mode`, `gpuav_ray_tracing_buffers_consistency`, and gates with `CanEnableGpuAV`.  
  - Heavy use of `CreatePipelineHelper`, `CreateComputePipelineHelper`, `OneOffDescriptorSet`, `vkt::Buffer/Image/PipelineLayout`, and `m_errorMonitor` for expected-success/warning behavior.
- **Dependencies:** Vulkan core + many extensions/features (`inline_uniform_block`, descriptor indexing, push descriptors, mutable descriptors, GPL, pipeline binary, shader module identifier, dynamic rendering, buffer device address, etc.), plus test framework wrappers in `../framework/*` and `gpuav_shaders_constants.h`.
- **Integration role:** Acts as compatibility/anti-regression coverage for GPU-AV across graphics/compute/ray-tracing paths and layer settings combinatorics (`INSTANTIATE_TEST_SUITE_P` for setting bitmasks).
- **Risks:**  
  - Very broad file; failures can be environment/feature-gating dependent and hard to localize.  
  - Multiple TODO/DISABLED sections indicate known gaps.  
  - One assertion appears suspicious: `ASSERT_TRUE(*data = test_data);` (assignment vs compare), which can hide failures.
- **Study notes:** Start from framework init helpers and parameterized setting suites, then map tests by theme: descriptor handling, pipeline lifetime/recovery, indirect draws/dispatch, shader instrumentation selection, and newer extension regressions.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_ray_hit_object.cpp`
- **Purpose:** Negative GPU-AV tests for hit-object ray tracing invocation reorder operations; validates that invalid runtime parameters trigger the correct VUIDs.
- **Important symbols/configuration:**  
  - `NegativeGpuAVRayHitObject` fixture (`GpuAVRayHitObjectTest` base).  
  - Shader calls under test: `hitObjectTraceRayEXT`, `hitObjectTraceRayMotionEXT`, `hitObjectTraceReorderExecuteEXT`, `hitObjectTraceMotionReorderExecuteEXT`, `hitObjectSetShaderBindingTableRecordIndexEXT`.  
  - Explicit `m_errorMonitor->SetDesiredError("VUID-...")` per case.
- **Dependencies:** Ray tracing pipeline, invocation reorder extension, optional motion blur/ray query paths, acceleration structure build helpers (`vkt::as::blueprint::*`), descriptor helpers, and `vkt::rt::Pipeline`.
- **Integration role:** Encodes spec conformance checks for runtime SPIR-V validation in GPU-AV for hit-object APIs, especially dynamic UB-driven invalid inputs.
- **Risks:**  
  - Bitmask literals (`0x100`, `0x200`, etc.) are compact but less self-documenting.  
  - Device capability checks (reorder props, limits) can skip coverage on some hardware.
- **Study notes:** Best read as a VUID map: each test mutates one parameter class (tmin/tmax, origin finiteness, flag conflicts, motion time, SBT index) and verifies exact error routing.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_ray_hit_object_positive.cpp`
- **Purpose:** Positive coverage for hit-object invocation reorder operations with valid parameter combinations.
- **Important symbols/configuration:**  
  - `GpuAVRayHitObjectTest::InitHitObjectTest` and `InitHitObjectMotionTest` centralize required extensions/features and GPU-AV init.  
  - `PositiveGpuAVRayHitObject` tests valid trace/reorder/motion/SBT-index scenarios; includes dynamic uniform-driven inputs.
- **Dependencies:** Same ray tracing stack as negative file, with motion blur and ray query added in specific tests.
- **Integration role:** Complements negative suite by proving legal combinations execute under GPU-AV without validation errors or hangs.
- **Risks:**  
  - One test is marked TODO due to GPU fault (`DynamicTminTmax`), signaling unstable/driver-sensitive area.  
  - Mostly “no-error” assertions; semantic output correctness is minimally checked.
- **Study notes:** Compare directly against the negative counterpart: same API surfaces, opposite parameter domains; useful for boundary-condition understanding.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_ray_query.cpp`
- **Purpose:** Negative GPU-AV tests for `rayQueryInitializeEXT` and related ray-query runtime checks across compute, graphics, and ray-gen contexts.
- **Important symbols/configuration:**  
  - `NegativeGpuAVRayQuery` fixture with `InitGpuAVRayQuery(...)` from positive companion file.  
  - Key invalid classes: negative `t_min`, `t_max < t_min`, invalid ray flag combinations, NaN/Inf origin values, TLAS not built/submitted, and “uninit query” safety paths.  
  - Selective instrumentation test using layer settings + debug object naming.
- **Dependencies:** `VK_KHR_ray_query`, acceleration structures, optional ray tracing pipeline for ray-gen path, test framework pipeline/descriptor/ray helpers, and GPU-AV shader constants (`kMaxErrorsPerCmd`).
- **Integration role:** Validates GPU-AV’s runtime SPIR-V diagnostics for ray query semantics and robustness (including anti-hang behavior).
- **Risks:**  
  - Runtime floating-point behavior assumptions (NaN/Inf generation) depend on shader/compiler behavior but are standard-driven.  
  - High reliance on asynchronous submit/wait ordering for reproducing TLAS state errors.
- **Study notes:** Group tests by shader stage (compute/ray-gen/fragment) and by invalid input category; this exposes how validation propagates across pipeline types.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_ray_query_positive.cpp`
- **Purpose:** Positive GPU-AV ray query tests proving valid query usage across compute, graphics, and ray-tracing pipelines.
- **Important symbols/configuration:**  
  - `GpuAVRayQueryTest::InitGpuAVRayQuery(...)` sets Vulkan 1.2 + `VK_KHR_ray_query` and required AS/BDA features.  
  - `PositiveGpuAVRayQuery` covers basic query invocation, dynamic `t_min/t_max`, valid dynamic flags, skip-triangles usage with required culling feature, and stage diversity (compute/vertex/ray-gen).
- **Dependencies:** Ray query + acceleration structure helpers, compute/graphics/ray tracing pipeline helpers, descriptor helpers.
- **Integration role:** Baseline “known-good” behavior for ray-query instrumentation; pairs with negative file to define accepted vs rejected runtime parameter space.
- **Risks:**  
  - Focus is stability/no-error, not detailed output verification.  
  - Some scenarios require optional features/extensions and may reduce effective run coverage via skips.
- **Study notes:** This file is the setup/reference for negative ray query tests; understanding its init contract is key before debugging failures in `gpu_av_ray_query.cpp`.

