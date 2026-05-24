# Research: sources/graphics/vulkan-validation-layers/tests/unit/shader_storage_image_positive.cpp

Source group: `group-022156-385c4e2fc99d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_storage_image.cpp`
- **Purpose:** Negative coverage for storage-image SPIR-V validation: missing image format rules, read/write-without-format capability/feature checks, decoration requirements, and component-count/format-compatibility mismatches.
- **Important symbols/config:** `NegativeShaderStorageImage`, helper `FormatComponentMismatchTest(std::string, VkFormat)`, frequent `SetTargetApiVersion`, `AddRequiredExtensions(VK_KHR_format_feature_flags2)`, `AddRequiredFeature(shaderStorageImageWriteWithoutFormat)`, and VUID checks like `08740`, `07027/07028`, `07112`, `08795/08796`.
- **Dependencies:** `VkLayerTest`, `CreateComputePipelineHelper`, `OneOffDescriptorSet`, `vkt::Image/ImageView`, raw SPIR-V ASM shaders, format-query helpers (`GetPhysicalDeviceFormatProperties2`, `FormatFeaturesAreSupported`).
- **Integration role:** Exercises runtime validation at shader-module creation and `vkCmdDispatch` time, including per-format feature behavior when `VK_KHR_format_feature_flags2` is present.
- **Risks:** High environment variance (format support, extension support) causes many skips; test behavior changes significantly with `VK_KHR_format_feature_flags2`; relies on hand-written SPIR-V and exact VUID strings.
- **Study notes:** Key distinction is **device-wide checks** (legacy path) vs **per-format checks** (format-feature-flags2 path). Also covers warning path (`Undefined-Value-StorageImage-FormatMismatch-ImageView`) vs hard errors.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_storage_image_positive.cpp`
- **Purpose:** Positive/allow-list scenarios for storage-image writes that should not trigger validation.
- **Important symbols/config:** `PositiveShaderStorageImage`; tests around “write more components” with `StorageImageExtendedFormats`, unknown-format write with `StorageImageWriteWithoutFormat`, spec-constant texel writes, multi-entrypoint module where invalid compute path is unused by graphics pipeline.
- **Dependencies:** same framework helpers as negative file plus `error_message/log_message_type.h` for success expectations.
- **Integration role:** Guards against false positives in component-width handling and entrypoint scoping (only active stage entrypoint should matter).
- **Risks:** Coverage is narrow; mostly dispatch/draw-without-error checks, so subtle warning regressions may slip unless explicitly expected.
- **Study notes:** Multi-entrypoint test is important for “do not validate unused stage entrypoint at draw time” behavior.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_storage_texel.cpp`
- **Purpose:** Negative validation for storage texel-buffer writes: component-count mismatch, unknown-format write rules, type mismatch, and per-format write-without-format constraints.
- **Important symbols/config:** `NegativeShaderStorageTexel`; VUIDs include `07112`, `04469`, `07753`, `07029`; uses `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`.
- **Dependencies:** pipeline/descriptor helpers, `vkt::Buffer`/`BufferView`, format-feature queries, and device-profile-layer hooks (`LoadDeviceProfileLayer`, `vkSetPhysicalDeviceFormatProperties2EXT`) to force edge conditions.
- **Integration role:** Complements storage-image tests by validating equivalent rules for buffer-backed image operations.
- **Risks:** Device-profile-layer-dependent test can skip/fail differently across environments; exact error count expectations (`SetDesiredError(..., 2)`) are brittle.
- **Study notes:** Includes both GLSL and SPIR-V ASM paths, useful for comparing compile-time vs runtime validation surfaces.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_storage_texel_positive.cpp`
- **Purpose:** Positive baseline for storage texel-buffer writes with extra components under `StorageImageExtendedFormats`.
- **Important symbols/config:** `PositiveShaderStorageTexel::BufferWriteMoreComponent`; format `VK_FORMAT_R32G32_UINT` with `Rg32ui` image-buffer type.
- **Dependencies:** descriptor/pipeline helpers and texel-buffer view setup.
- **Integration role:** Confirms validator allows legal widening behavior for texel-buffer writes.
- **Risks:** Single-test file; limited guard against regressions outside this one pattern.
- **Study notes:** Acts as the direct positive counterpart to negative “write less component” texel tests.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_untyped.cpp`
- **Purpose:** Negative tests for `VK_KHR_shader_untyped_pointers` rules: descriptor accessibility, atomic restrictions, feature/capability gating, push-constant 8/16-bit constraints, workgroup layout limits, malformed `OpUntypedVariableKHR`.
- **Important symbols/config:** `NegativeShaderUntyped`; extensions/features include untyped pointers, shader object, dynamic rendering, workgroup explicit layout, shader atomic float; VUIDs like `06340`, `06372`, `06278`, `07988`, `06330`, `06333`, `06530`, `11167`.
- **Dependencies:** `shader_object_helper.h`, pipeline helpers, descriptor helpers, SPIR-V ASM assembly utilities.
- **Integration role:** Validates newer SPIR-V extension interactions with core runtime validation and shader-object creation paths.
- **Risks:** Extension-heavy and feature-heavy; many tests are fragile to capability support and driver/toolchain SPIR-V parsing differences.
- **Study notes:** Good map of where validation is expected: shader creation, pipeline creation, and runtime dispatch/draw each catch different classes.

## `sources/graphics/vulkan-validation-layers/tests/unit/shader_untyped_positive.cpp`
- **Purpose:** Positive coverage for basic untyped pointer usage and atomic store flows, plus struct layout cases tied to 8/16-bit push-constant discussions.
- **Important symbols/config:** `PositiveShaderUntyped`; baseline tests `Basic`, `Atomics`; additional tests reference issue `#9364`.
- **Dependencies:** `shader_helper.h`, `VkLayerTest`, SPIR-V ASM creation helpers.
- **Integration role:** Serves as non-regression suite for accepted untyped-pointer constructs.
- **Risks:** Some “positive” tests still register expected errors and call `Finish()`; naming/intent is potentially confusing and may indicate transitional expectations around known issue behavior.
- **Study notes:** Distinguish true pass-path tests (`Basic`, `Atomics`) from issue-tracking tests retained in positive file for behavior pinning.

## `sources/graphics/vulkan-validation-layers/tests/unit/sparse_buffer.cpp`
- **Purpose:** Negative validation for sparse buffer binding and sparse-memory alias/copy hazards.
- **Important symbols/config:** `NegativeSparseBuffer`; checks `VkSparseMemoryBind` size/alignment/offset/type/flags validity; overlap detection for `vkCmdCopyBuffer` reported at submit; feature-gated buffer-create flag tests.
- **Dependencies:** `layer_validation_tests.h`, `utils/cast_utils.h`, sparse-capable queue discovery, semaphores/fences, `vkt::Buffer/DeviceMemory`.
- **Integration role:** Ensures queue-bind sparse validation and cross-resource memory overlap logic are enforced, including submit-time hazard detection.
- **Risks:** Strong dependency on device sparse queue support and memory alignment behavior; multi-error count assertions can be platform-sensitive.
- **Study notes:** Important behavioral point: some overlap errors are expected at **queue submit**, not command recording.

## `sources/graphics/vulkan-validation-layers/tests/unit/sparse_buffer_positive.cpp`
- **Purpose:** Positive sparse-buffer flows proving legal copy/bind patterns, including rebinding to non-overlapping memory and empty sparse submissions.
- **Important symbols/config:** `PositiveSparseBuffer`; multiple non-overlap copy scenarios (`NonOverlappingBufferCopy*`) and `BindSparseEmpty`.
- **Dependencies:** sparse queue, semaphores/fences, buffer/memory helpers.
- **Integration role:** Regression shield against over-eager overlap validation and false positives in sparse workflows.
- **Risks:** Async sequencing correctness relies on semaphore/fence ordering; skips on platforms without sparse-capable queues.
- **Study notes:** Highlights that overlap checks are in **buffer address space semantics** and affected by rebind state at submit time.

## `sources/graphics/vulkan-validation-layers/tests/unit/sparse_image.cpp`
- **Purpose:** Broad negative suite for sparse image/buffer rules: create-flag legality, residency capability constraints, bind parameter validity, memory-type/lazy/external-handle compatibility, granularity/alignment/subresource correctness.
- **Important symbols/config:** `NegativeSparseImage`; key areas include `VkImageCreateInfo` sparse flag VUIDs, `VkSparseImageMemoryBind` offset/extent/aspect checks, and external-memory mismatch VUIDs (`02730/02731/02732/02733`) for export/import paths.
- **Dependencies:** `external_memory_sync.h`, sparse queue support, external memory extensions (`KHR_external_memory*`, maintenance5), platform-specific handle paths (`_WIN32` vs fd).
- **Integration role:** Central conformance guard for sparse image memory binding and extension interactions.
- **Risks:** High environmental variability (extensions, memory types, external handle support, mock ICD limitations); many conditional skips can reduce effective coverage on some setups.
- **Study notes:** Good reference for distinguishing opaque sparse binds (`VkSparseMemoryBind`) vs tiled sparse image binds (`VkSparseImageMemoryBind`) and their different VUID families.

## `sources/graphics/vulkan-validation-layers/tests/unit/sparse_image_positive.cpp`
- **Purpose:** Positive sparse-image workflows: multi-range binds, unbind-and-free lifecycle, metadata binding, sparse texture shader usage, and basic image bind submission.
- **Important symbols/config:** `PositiveSparseImage`; tests `MultipleBinds`, `BindFreeMemory`, `BindMetadata`, `OpImageSparse`, `BindImage`.
- **Dependencies:** pipeline/descriptor helpers for shader test, sparse queue support, descriptor image/sampler setup, sparse memory requirement queries.
- **Integration role:** Ensures validator accepts legitimate sparse image operations across memory management and shader access paths.
- **Risks:** Metadata test depends on device exposing metadata sparse requirements; shader sparse-texture test depends on `shaderResourceResidency`.
- **Study notes:** `OpImageSparse` case is the key runtime integration path connecting sparse resource binding and fragment shader sparse sampling ops.

