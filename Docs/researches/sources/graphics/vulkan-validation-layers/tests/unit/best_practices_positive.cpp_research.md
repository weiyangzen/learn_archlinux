# Research: sources/graphics/vulkan-validation-layers/tests/unit/best_practices_positive.cpp

Source group: `group-022108-21e08af94be0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/atomics.cpp`

- **Purpose:** Negative validation coverage for atomic ops across shader stages/storage classes/formats. Tests that missing feature bits or mismatched bound resource formats trigger expected VUIDs at module creation, pipeline creation, or dispatch/draw time.
- **Important symbols/config:** `class NegativeAtomic`; heavy use of `AddRequiredExtensions`, `AddRequiredFeature`, `CreatePipelineHelper::OneshotTest`, `CreateComputePipelineHelper`, `m_errorMonitor->SetDesiredError(...)`. Central VUID clusters include `NonWritable-06340/06341`, `RuntimeSpirv-None-*`, and `SampledType-04470..04474`.
- **Dependencies:** `layer_validation_tests.h`, `pipeline_helper.h`, wrapper types (`VkShaderObj`, `vkt::Image`, `vkt::Buffer`, descriptor helpers, command buffer wrappers), GLSL/SPIR-V assembly compilation paths (`SPV_SOURCE_GLSL_TRY`, `SPV_SOURCE_ASM`).
- **Integration role:** Acts as regression net for core validation layer atomic capability checks, descriptor format/type compatibility, sparse image atomic constraints, mesh-shader atomic paths, shader object path, and extension-feature matrix enforcement (`VK_EXT_shader_atomic_float`, `_float2`, `_image_atomic_int64`, `VK_KHR_shader_atomic_int64`, `VK_NV_shader_atomic_float16_vector`).
- **Risks:** Some cases are toolchain/driver sensitive (explicit `InitFromGLSLTry`, duplicate expected shader-module VUIDs, skip paths when formats support forbidden features). Large VUID surface makes churn likely when spec text or validation wording changes.
- **Study notes:** Best read by feature family: pipeline stores/atomics flags, int64 atomics, float atomics, float2 min/max, image/buffer-view sampled type mismatches, then special regressions (`VertexPipelineStoresAndAtomics` issue case).

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/atomics_positive.cpp`

- **Purpose:** Positive counterparts confirming legal atomic usage does **not** produce validation errors when required extension/feature combos are enabled.
- **Important symbols/config:** `class PositiveAtomic`; conditional execution based on queried feature structs (`VkPhysicalDeviceShaderAtomicFloatFeaturesEXT`, float2 chain), `OneshotTest` pipelines, and explicit success scenarios like sparse int64 image atomics and physical-storage-buffer-pointer atomics.
- **Dependencies:** Same framework/pipeline helpers as negative tests, plus feature-query setup via `InitFramework` + `GetPhysicalDeviceFeatures2` + `InitState`.
- **Integration role:** Prevents over-validation regressions by proving accepted paths for int64, float, float2, float16 vector atomics, shader object/dynamic paths, and special SPIR-V forms (`OpConvertUToPtr`, `OpImageTexelPointer` without atomic use).
- **Risks:** Feature-conditional branching means coverage differs by GPU/runtime capabilities; some shader compile paths can be skipped (`override_skip_`) if compiler support varies.
- **Study notes:** Pair each test with the matching negative test to see exact boundary: same operation, but with the missing bit enabled (or resource format corrected).

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/best_practices.cpp`

- **Purpose:** Negative/perf-warning validation for Best Practices layer behavior across API usage patterns (render pass usage, swapchain setup, descriptor pools, synchronization/barriers, push constants, events, queue ownership, mesh workgroup sizing, etc.).
- **Important symbols/config:** `VkBestPracticesLayerTest::InitBestPracticesFramework` and `InitBestPractices` are key entry points; uses `VkLayerSettingsCreateInfoEXT` to enable BP/vendor checks. Warning IDs are `BestPractices-*`; some tests whitelist core VUIDs via `SetAllowedFailureMsg`.
- **Dependencies:** Core unit-test framework plus helpers (`render_pass_helper.h`, `descriptor_helper.h`, `sync_helper.h`, `thread_helper.h`), swapchain/surface setup, optional extension/feature gates.
- **Integration role:** Validates that BP layer emits targeted guidance (performance/usability) rather than hard spec errors, and handles complex runtime contexts (secondary command buffers, multi-queue ownership transfers, dynamic rendering, submit variants, threading).
- **Risks:** Highly environment-dependent: platform checks (`MockICD`, surface/present modes, queue families, format support), vendor-specific warnings, and optional extension availability can reduce determinism and produce frequent skips.
- **Study notes:** The file is organized by warning theme; start from init helpers, then scan by domain: swapchain/query hygiene, render pass/clear patterns, descriptor pool pressure, sync/barriers, events, and modern features (dynamic rendering, sync2, maintenance9, mesh).

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/best_practices_positive.cpp`

- **Purpose:** Positive BP tests ensuring valid patterns do not trigger warnings/errors (null-handle destroy/free behavior, descriptor set binding edge cases, legal dynamic-state usage, correctly-set push constants, proper event reset flows, shader object draw path, etc.).
- **Important symbols/config:** `class VkPositiveBestPracticesLayerTest`; pervasive `m_errorMonitor->ExpectSuccess(...)`; targeted regressions from issue links (e.g., descriptor-set gap binding, vertex buffer usage across pipeline switches).
- **Dependencies:** BP framework init from base class, plus `pipeline_helper.h`, `descriptor_helper.h`, dynamic rendering/shader object/feature gates where needed.
- **Integration role:** Guards against false positives in BP layer and complements `best_practices.cpp` by defining accepted usage boundaries under the same subsystems.
- **Risks:** Some tests are constrained to specific environments (`MockICD` only, present mode availability), so pass/fail matrix varies across test rigs.
- **Study notes:** Use this file with `best_practices.cpp` as a warning/no-warning pairbook: each positive case documents an intended safe idiom that should remain warning-free over refactors.

