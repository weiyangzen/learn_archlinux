# Research: sources/graphics/vulkan-validation-layers/tests/unit/android_external_resolve_positive.cpp

Source group: `group-022107-a3de695510b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [amd_best_practices.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/amd_best_practices.cpp)
- **Purpose:** Negative/perf-warning unit tests for AMD best-practices validation (`validate_best_practices_amd`), mostly asserting specific warning IDs for image usage, pipeline creation, synchronization, submissions, and compute workgroup sizing.
- **Important symbols/config:** `kEnableAMDValidation`, `VkAmdBestPracticesLayerTest`, heavy use of `m_errorMonitor->SetDesiredFailureMsg(...)`; many threshold-style tests (`TooManyPipelines`, barrier count, submission count, fence/semaphore count).
- **Dependencies:** `layer_validation_tests.h`, `pipeline_helper.h`, Vulkan wrappers (`vkt::Image`, `vkt::DescriptorPool`, `vkt::Semaphore`, etc.), GLSL-to-SPIR-V path for compute tests, optional `VK_KHR_maintenance5`.
- **Integration role:** Guards AMD-specific performance heuristics from regressions; validates warning routing at API call sites (`vkCreateImage`, `vkCmdCopyImage`, `vkCreateDevice`, pipeline creation/layout, command buffer behavior).
- **Risks:** Warning thresholds and message IDs are brittle to tuning/spec wording updates; some tests are intentionally skipped/disabled (`AMD_LONG_RUNNING_TEST`), so long-path coverage can drift; several tests allow/ignore unrelated VUIDs, which may mask signal quality.
- **Study notes:** Good map of AMD guidance themes: avoid mutable/concurrent/storage RT patterns, avoid `GENERAL` layout overuse, keep pipeline layouts compact, reduce tiny submissions/barrier churn, favor workgroup multiples of 64.

### [android_external_resolve.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/android_external_resolve.cpp)
- **Purpose:** Negative tests for `VK_ANDROID_external_format_resolve` across render pass, framebuffer, imageless framebuffer, dynamic rendering, pipeline creation, and in-render-pass barriers.
- **Important symbols/config:** `NegativeAndroidExternalResolve`, `InitBasicAndroidExternalResolve()`, `nullColorAttachmentWithExternalFormatResolve` feature-property branching, repeated AHB setup with `VkExternalFormatANDROID` and YCbCr conversion, extensive VUID assertions (`093xx` family plus related core VUIDs).
- **Dependencies:** Android-only gate `VK_USE_PLATFORM_ANDROID_KHR`; framework helpers (`android_hardware_buffer.h`, `render_pass_helper.h`, `pipeline_helper.h`), dynamic rendering features/extensions, synchronization2, extended dynamic state 3, tile shading QCOM in one test.
- **Integration role:** Regression net for nuanced spec contracts around external-format resolve semantics, especially compatibility rules between color/resolve attachments and null-color behavior.
- **Risks:** Highly environment-dependent (AHB allocation, device feature matrix) causing frequent skips; many tests intentionally add allowed failures due to driver quirks or prerequisite VUIDs, reducing strictness; dense setup duplication increases maintenance cost.
- **Study notes:** This file is the main negative-spec oracle for external-format-downsample behavior; pay attention to property-conditioned behavior (`nullColorAttachmentWithExternalFormatResolve`) and distinction between render-pass path vs dynamic-rendering path.

### [android_external_resolve_positive.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/android_external_resolve_positive.cpp)
- **Purpose:** Positive coverage ensuring valid external-format-resolve usage does not trigger errors/warnings.
- **Important symbols/config:** `AndroidExternalResolveTest::InitBasicAndroidExternalResolve()` initializes API 1.2 + required extensions/features and caches `nullColorAttachmentWithExternalFormatResolve`; `PositiveAndroidExternalResolve` tests render pass/framebuffer, imageless framebuffer, dynamic rendering, and allowed pipeline barrier case.
- **Dependencies:** Same Android/AHB + helper stack as negative file; depends on proper YCbCr conversion creation and external format propagation.
- **Integration role:** Complements negative tests by proving legal constructions succeed, reducing false-positive risk in validation logic.
- **Risks:** Positive tests still set some `SetAllowedFailureMsg` for known driver/validation noise; if noise changes, tests may hide unintended regressions.
- **Study notes:** Compare directly against negative counterparts to understand exact boundary between valid/invalid usage patterns (especially usage flags and null-color attachment semantics).

### [android_hardware_buffer.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/android_hardware_buffer.cpp)
- **Purpose:** Large negative suite for `VK_ANDROID_external_memory_android_hardware_buffer` import/export correctness, image/buffer/tensor binding contracts, allocation rules, and API misuse VUID coverage.
- **Important symbols/config:** `NegativeAndroidHardwareBuffer`; repeated helper patterns with `vkt::AHB`, `VkImportAndroidHardwareBufferInfoANDROID`, `VkExternalFormatANDROID`, `SetAllocationInfoImportAHB(...)`; broad VUID coverage around format/usage/tiling/mip/dedicated allocation/handle-type compatibility.
- **Dependencies:** Android platform gate; optional extension/feature branches (`VK_ARM_tensors`, maintenance4, mock Android guards); test wrappers (`vkt::Image`, `vkt::Buffer`, `vkt::DeviceMemory`).
- **Integration role:** Core conformance-style guardrails for AHB interoperability paths in validation layers, including uncommon edge APIs (`vkGetDeviceImageMemoryRequirementsKHR`, export/import handle checks).
- **Risks:** Driver variability is explicitly acknowledged (unexpected VUID allowances, skip paths for buggy behavior), so determinism is limited; some disabled blocks (`DISABLEUNTILAHBWORKS`) indicate incomplete coverage areas.
- **Study notes:** Use this as reference for precise import/export preconditions: external format rules, required usage flags, dedicated vs non-dedicated constraints, and resource-creation handleType coupling.

### [android_hardware_buffer_positive.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/android_hardware_buffer_positive.cpp)
- **Purpose:** Positive-path validation that AHB import/export and binding workflows succeed for buffers/images, depth/stencil, external formats, and maintenance4 memory-requirements query.
- **Important symbols/config:** `PositiveAndroidHardwareBuffer`; canonical setup flow: create resource with external handle type, query AHB properties, build import/export allocation chain, bind/export.
- **Dependencies:** Android extension gate, optional maintenance4, sampler YCbCr/external format handling via AHB properties.
- **Integration role:** Ensures validation layer does not over-report errors for legal AHB interoperability scenarios.
- **Risks:** Hardware/driver dependencies still cause skips (allocation failures, buggy externalFormat reporting); positive coverage may not exercise all corner cases from negative suite.
- **Study notes:** Good minimal templates for “known-good” AHB integration patterns in tests and sample code.

### [arm_best_practices.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/tests/unit/arm_best_practices.cpp)
- **Purpose:** Arm Mali-oriented best-practices performance warning tests (`validate_best_practices_arm`) across sampling, render pass usage, descriptor reuse, index locality/cache behavior, swapchain mode, depth pre-pass, and compute workgroup heuristics.
- **Important symbols/config:** `kEnableArmValidation`, `VkArmBestPracticesLayerTest`, local helper `VkConstantBufferObj` for mapped index data analysis; heavy warning-ID assertions for perf diagnostics.
- **Dependencies:** `pipeline_helper.h`, `render_pass_helper.h`, `binding.h`, algorithm utilities; relies on mapped CPU-visible buffers for index-pattern analysis; uses queue/swapchain/surface setup in present-mode test.
- **Integration role:** Exercises Arm-specific heuristic analyzers (sparse indices, post-transform cache thrash, spatial locality, redundant tile attachments/clears/stores) and general perf-best-practice hooks.
- **Risks:** Some tests are complex and platform-sensitive (MockICD skips, extra allowed failures); warning behavior tied to heuristic thresholds can be noisy over time; there appears to be suspicious duplicated `EndRenderPass()` calls in `RedundantAttachment` blocks that could indicate test fragility.
- **Study notes:** This file is a practical catalog of tile-based GPU anti-patterns; especially useful for understanding when the layer infers expensive readbacks/redundant tile traffic and compute dispatch inefficiency.

