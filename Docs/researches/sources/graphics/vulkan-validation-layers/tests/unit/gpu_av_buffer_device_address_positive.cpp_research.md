# Research: sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_buffer_device_address_positive.cpp

Source group: `group-022125-89e96db6aec8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_buffer_device_address_positive.cpp`
- **Purpose:** Positive regression suite for GPU-AV Buffer Device Address (BDA) instrumentation; verifies valid BDA usage does **not** trigger false OOB/range errors.
- **Important symbols/config:** `GpuAVBufferDeviceAddressTest::InitGpuVUBufferDeviceAddress(bool safe_mode)`, required features `bufferDeviceAddress`, `shaderInt64`, plus targeted extension toggles (`scalarBlockLayout`, `relaxed_block_layout`, Slang support paths, shader object/GPL/dynamic rendering paths).
- **Coverage shape:** Mix of graphics+compute, GLSL+SPIR-V ASM+Slang, push constants/descriptors, nested pointer chains, linked lists, struct copies, atomics/memory model operands, and compatibility scenarios (shared pipeline layout subsets, concurrent command buffers).
- **Dependencies:** Test framework helpers (`CreatePipelineHelper`, `CreateComputePipelineHelper`, descriptor helpers, `VkShaderObj`, queue/command helpers), Vulkan extensions/features for BDA and advanced shader modes.
- **Integration role:** Guards GPU-AV BDA instrumentation logic against over-reporting across many real shader patterns and past bug reports (several tests reference GitHub issues).
- **Risks:** Heavy feature matrix can skip on many drivers; many tests assert “no validation error” only (limited data verification in some cases); unsafe mode (`safe_mode=false`) cases rely on nuanced range logic and are regression-sensitive.
- **Study notes:** This file is the main “false-positive firewall” for BDA; if BDA checks regress, likely breakpoints are struct-range inference, access-chain analysis, and push-constant pointer tracking.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_cooperative_vector.cpp`
- **Purpose:** Negative GPU-AV tests for `VK_NV_cooperative_vector` runtime validation.
- **Important symbols/config:** `NegativeGpuAVCooperativeVector::RunTest(expected_error, shaderBody)` centralizes setup and dispatch; enables cooperative vector + replicated composites + BDA requirements.
- **Dependencies:** NV cooperative vector extension, `GL_NV_cooperative_vector` shader extension, GPU-AV test harness.
- **Integration role:** Encodes expected VUIDs for alignment/offset/stride misuse in cooperative vector ops.
- **Risks:** All listed test cases are `DISABLED_`, so coverage intent exists but currently inactive; regressions in this area may go unnoticed in CI.
- **Study notes:** Useful as a template for re-enabling when runtime support stabilizes; each disabled case maps clearly to a specific VUID family (`10096`–`10101`).

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_cooperative_vector_positive.cpp`
- **Purpose:** Positive “happy path” for cooperative vector instrumentation.
- **Important symbols/config:** Single `CooperativeVector` test enabling broad feature set (`cooperativeVectorTraining`, int8/float16, memory model, replicated composites, BDA).
- **Dependencies:** Same NV cooperative vector stack plus shader arithmetic type extensions.
- **Integration role:** Confirms GPU-AV can instrument and run cooperative vector load/matmul/matmuladd/store/reduce/outer-product without spurious errors.
- **Risks:** Single scenario; limited output assertions (primarily no-error execution), so semantic correctness beyond crash/validation behavior is minimally checked.
- **Study notes:** Good baseline for adding more positive matrix layout/data-shape variants.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_copies.cpp`
- **Purpose:** Negative GPU-AV checks for copy commands that write invalid depth values into depth formats.
- **Important symbols/config:** Tests around `CmdCopyBufferToImage`, `CmdCopyBufferToImage2`, and `CmdCopyMemoryToImageKHR`; expect errors for depth floats outside `[0,1]`.
- **Dependencies:** Core copy commands, Vulkan 1.3 and optional `VK_KHR_device_address_commands`, 8-bit storage where needed.
- **Integration role:** Verifies GPU-AV post-copy validation catches invalid depth payloads, including packed `D32_SFLOAT_S8_UINT` layouts and offset math.
- **Risks:** Offset-dependent expected messages are brittle if instrumentation/report formatting changes; duplicated desired-error lines depend on multiple violating regions.
- **Study notes:** Good source to understand GPU-AV’s copy payload scanning and byte-offset reporting strategy.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_copies_positive.cpp`
- **Purpose:** Positive counterpart for copy validation and command-buffer lifecycle handling.
- **Important symbols/config:** Valid depth ranges (`0.0/1.0`), multi-submit/re-submit/batch-submit patterns, copy-commands-2 paths.
- **Dependencies:** Same copy APIs and test command/queue wrappers.
- **Integration role:** Ensures GPU-AV internal state/resources for copy tracking remain stable across repeated submissions and multiple command buffers.
- **Risks:** Mostly no-error tests; if a logical regression doesn’t surface as validation noise/crash, it may slip through.
- **Study notes:** `CopyBufferToImageTwoSubmit`, `Resubmit`, `BatchSubmit` are key for lifetime/state regression triage.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_copy_memory_indirect.cpp`
- **Purpose:** Negative tests for `VK_KHR_copy_memory_indirect` GPU-AV validation.
- **Important symbols/config:** Uses `GpuAVCopyMemoryIndirect` fixture init; validates `VkCopyMemoryIndirectCommandKHR`/`VkCopyMemoryToImageIndirectCommandKHR` constraints (alignment, size, null addresses, extent params).
- **Dependencies:** `VK_KHR_copy_memory_indirect`, optional `indirectMemoryToImageCopy`, sync2 for GPU-updated indirect data.
- **Integration role:** Exercises GPU-AV validation of indirect command payloads sourced from device memory, including runtime-updated command buffers.
- **Risks:** `NullAddress` test appears to overwrite index `0` twice (likely intended second entry); still useful but less explicit. Large-copy-count test depends on message indexing (`copy [511]`).
- **Study notes:** Strong file for understanding GPU-AV’s indirect-command parsing, per-copy diagnostics, and synchronization-sensitive validation timing.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_copy_memory_indirect_positive.cpp`
- **Purpose:** Positive tests for indirect memory copy functionality and fixture initialization.
- **Important symbols/config:** Defines `GpuAVCopyMemoryIndirect::InitGpuAVCopyMemoryIndirect(bool safe_mode)`; tests basic copy, multi-copy, image copy, and GPU-updated indirect command with barrier.
- **Dependencies:** Copy-memory-indirect extension, BDA, optional sync2/image-indirect feature.
- **Integration role:** Confirms valid indirect command streams execute under GPU-AV without false errors and with expected data movement.
- **Risks:** Some tests rely on no-error execution more than deep verification (`Image`, `GpuUpdate`); safe mode often disabled to focus on behavior under broader instrumentation.
- **Study notes:** Pair with negative file to map each VUID-trigger case to a corresponding valid pattern.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_debug_printf.cpp`
- **Purpose:** Validates coexistence and configurability of GPU-AV and `GL_EXT_debug_printf`.
- **Important symbols/config:** `NegativeGpuAVDebugPrintf` helper methods: `InitGpuAvDebugPrintfFramework`, `InitWithLayerSettings`, `GetGpuAvDebugPrintfValidationFeatures`, `BasicComputeTest`. Layer settings tested: `printf_enable`, `gpuav_enable`, `gpuav_shader_instrumentation`, `printf_only_preset`.
- **Dependencies:** `VK_EXT_validation_features`, `VK_KHR_shader_non_semantic_info`, optional graphics paths (GPL, shader object, dynamic rendering).
- **Integration role:** Ensures correct interaction between error reporting (GPU-AV) and info logging (printf) under various layer-setting combinations and pipeline architectures.
- **Risks:** Message-count assertions (e.g., expected 3 repeats on draw) can be sensitive to instrumentation changes; robustness feature is required in “GPU-AV off” cases to avoid crashes.
- **Study notes:** Best reference for debugging expected behavior when users report “missing printf” or “unexpected GPU-AV still active.”

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_buffer.cpp`
- **Purpose:** Negative descriptor-buffer GPU-AV tests, mostly placeholders for unsupported scenarios.
- **Important symbols/config:** `NegativeGpuAVDescriptorBuffer` on top of `GpuAVDescriptorBuffer`; tests marked `DISABLED_` with TODOs for missing GPU-AV support.
- **Dependencies:** `VK_EXT_descriptor_buffer`, BDA, maintenance5/descriptor indexing in specific paths.
- **Integration role:** Documents intended future coverage: no descriptor data, wrong descriptor address placement, and post-processing-only checks with descriptor buffer mode.
- **Risks:** Since disabled, these do not protect current behavior; potential gaps around descriptor-buffer-specific GPU-AV validation remain.
- **Study notes:** Valuable roadmap file for upcoming GPU-AV descriptor-buffer feature parity work.

### `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_descriptor_buffer_positive.cpp`
- **Purpose:** Positive suite for descriptor-buffer mode with GPU-AV, including compute, graphics, descriptor indexing, and BDA+Slang patterns.
- **Important symbols/config:** `GpuAVDescriptorBuffer::InitBasicDescriptorBuffer(...)`; explicit descriptor encoding via `vk::GetDescriptorEXT`; pipeline flag `VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`; descriptor buffer binding offsets/alignment handling.
- **Dependencies:** `VK_EXT_descriptor_buffer`, BDA, optional descriptor indexing/partially-bound/runtime array features, Slang support.
- **Integration role:** Confirms GPU-AV correctly handles descriptor-buffer workflows (manual descriptor memory population, multiple descriptor buffers, mixed resource types).
- **Risks:** Some tests are stress/no-crash oriented (`ForceNullDescriptor`) and note known platform instability (Lavapipe). Manual offset math is error-prone if descriptor property assumptions change.
- **Study notes:** Core reference for implementing new descriptor-buffer GPU-AV tests; especially useful for correct `GetDescriptorEXT` + binding-offset usage patterns.

