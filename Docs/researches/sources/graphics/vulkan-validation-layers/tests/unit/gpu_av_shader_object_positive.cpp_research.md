# Research: sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_shader_object_positive.cpp

Source group: `group-022134-e9c01d03125a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_ray_tracing_positive.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_ray_tracing_positive.cpp)
- **Purpose:** Positive GPU-AV ray tracing coverage: verify valid RT pipeline/AS setups do not produce false positives across standard, descriptor-buffer, deferred-build, multi-entrypoint, and AS update scenarios.
- **Important symbols/config:** `PositiveGpuAVRayTracing`, `vkt::rt::Pipeline`, `vkt::as::BuildGeometryInfoKHR`, `vkt::rt::TraceRaysSbt`; repeated `AddRequiredFeature(...)` gates (`rayTracingPipeline`, `accelerationStructure`, `bufferDeviceAddress`, plus case-specific features like `descriptorBuffer`, `rayTraversalPrimitiveCulling`).
- **Dependencies:** Test framework helpers (`layer_validation_tests.h`, `ray_tracing_objects.h`, `descriptor_helper.h`, `gpu_av_helper.h`), Vulkan RT commands (`CmdTraceRaysKHR`, AS build paths), GLSL/HLSL/SPIR-V/Slang shader ingestion paths.
- **Integration role:** Exercises GPU-AV instrumentation in realistic RT flows, including descriptor models (`VkDescriptorSet` and `VK_EXT_descriptor_buffer`), TLAS/BLAS lifecycle edge cases, and indirect signal checks via mapped debug buffers.
- **Risks:** Highly feature/hardware dependent (many skips), hardcoded shader literals and numeric masks (`0x100`, `16`) are brittle, and positive tests with complex AS memory aliasing can be sensitive to backend behavior.
- **Study notes:** Good reference file for RT validation-safe patterns: dynamic ray params via UBO, multi-entry SPIR-V linking behavior, AS update invariants (`primitiveOffset`, alternate buffers), and “valid-but-suspicious” inputs like zero BLAS address in TLAS.

### [sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_shader_debug_info.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_shader_debug_info.cpp)
- **Purpose:** Negative tests focused on GPU-AV error-report postprocessing and source mapping quality (OpLine/OpSource and NonSemantic debug info), plus command/pipeline/shader handle context formatting.
- **Important symbols/config:** `NegativeGpuAVShaderDebugInfo`, helper `BasicSingleStorageBufferComputeOOB(...)`; targeted expected strings/regex for line/column snippets, invocation IDs, debug label stacks, command indices, and object names.
- **Dependencies:** Buffer-device-address compute OOB setup, SPIR-V assembly test shaders, `VK_KHR_shader_non_semantic_info`, `VK_KHR_shader_relaxed_extended_instruction`, `VK_EXT_debug_utils`, `VK_EXT_shader_object`, descriptor indexing, GPL, Slang-style debug metadata.
- **Integration role:** Validates the diagnostics pipeline after runtime detection: mapping low-level faults to user-facing source lines, preserving context across primary/secondary command buffers, and handling metadata gaps/fallbacks.
- **Risks:** String-match assertions are intentionally strict and can fail on formatting changes; multiple tests rely on nuanced debug label lifetime behavior and edge-case command-buffer sequencing; some tests are disabled/TODO, signaling incomplete coverage.
- **Study notes:** This is the main reference for GPU-AV message UX contracts: precedence/fallback between `OpLine` and `DebugLine`, handling `OpSourceContinued`/`DebugSourceContinued`, and “Unknown” fallbacks when action/error limits are exceeded.

### [sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_shader_object_positive.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_shader_object_positive.cpp)
- **Purpose:** Positive GPU-AV coverage for `VK_EXT_shader_object`: ensure shader-object workflows (dynamic rendering, indirect draw/dispatch, binary export/import) behave correctly with instrumentation.
- **Important symbols/config:** `PositiveGpuAVShaderObject`, `InitBasicShaderObject()`, `vkt::Shader`, `ShaderCreateInfo(...)`, `vk::GetShaderBinaryDataEXT`; push-constant restoration tests across graphics+compute and stage-specific ranges.
- **Dependencies:** `shader_object_helper.h`, pipeline helpers, dynamic rendering extension/feature, optional BDA for push-constant pointer payloads, descriptor set layouts compatible with shader objects.
- **Integration role:** Confirms GPU-AV compatibility beyond classic pipelines: mixed shader-object and pipeline dispatch paths, instrumentation selection behavior, and shader binary round-trip validity.
- **Risks:** Mostly “no error expected” flows, so regressions may appear as runtime/assert behavior rather than explicit VUID checks; correctness depends on careful push-constant range/layout consistency across stages.
- **Study notes:** Useful for understanding how GPU-AV preserves/restores user push constants during internal instrumentation and how to construct shader objects from SPIR-V binaries with descriptor-set layout linkage.

### [sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_shader_sanitizer.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_shader_sanitizer.cpp)
- **Purpose:** Negative tests for SPIR-V sanitizer instrumentation: arithmetic/domain hazards (divide-by-zero, `pow`, `atan2`, NaN min/max), image gather misuse, and cooperative-matrix alignment rules.
- **Important symbols/config:** `NegativeGpuAVShaderSanitizer` (inherits `GpuAVGpuAVShaderSanitizer`), `SimpleZeroComputeTest(...)`, `CoopMatAlignmentTest(...)`, `InitCoopMatFp16()`, and explicit expected tags like `SPIRV-Sanitizer-Divide-By-Zero`.
- **Dependencies:** GLSL and SPIR-V assembly ingestion, optional features (`shaderInt64`, `shaderFloat64`, `shaderInt8`, `storageBuffer8BitAccess`, cooperative matrix + Vulkan memory model, BDA), cooperative matrix helper utilities.
- **Integration role:** Verifies sanitizer pass inserts/executes runtime checks and emits stable diagnostics through GPU-AV infrastructure, including extension-specific VUID paths (e.g., cooperative matrix load alignment).
- **Risks:** Very capability-sensitive (many feature gates/skips), manual SPIR-V snippets are fragile to tooling/spec evolution, and error text coupling can cause churn when sanitizer wording changes.
- **Study notes:** Strong catalog of sanitizer rule coverage and operand patterns (scalar/vector, constant/null divisor, type-width variants), plus a practical template for generating many SPIR-V test variants from shared string scaffolding.

