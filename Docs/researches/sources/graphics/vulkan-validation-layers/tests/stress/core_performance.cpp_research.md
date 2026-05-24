# Research: sources/graphics/vulkan-validation-layers/tests/stress/core_performance.cpp

Source group: `group-022105-1e8a8f2f3af2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/stress/CMakeLists.txt`

- **Purpose**: Defines the `vk_layer_validation_stress` test executable and its test discovery/install behavior for stress/performance-focused validation-layer tests.
- **Important symbols/config**:
- `if (ANDROID) return()`: skips building this target on Android (comment indicates APK only includes `vk_layer_validation_tests`).
- `target_sources(...)`: includes `core_stress.cpp`, `gpu_av_stress.cpp`, `sync_val_stress.cpp`, `core_performance.cpp`.
- `add_dependencies(vk_layer_validation_stress vvl)`: explicit dependency on validation layer build target.
- `target_link_libraries(... vk_test_framework)`: hooks test binary to shared test harness.
- `RUNTIME_OUTPUT_DIRECTORY "$<TARGET_FILE_DIR:vk_layer_validation_tests>"`: co-locates stress binary with main test binary.
- `SLANG_INSTALL_DIR` conditionals: optional Slang runtime configuration/install integration.
- `gtest_discover_tests(... DISCOVERY_TIMEOUT 100)` gated by `VVL_SKIP_GTEST_DISCOVERY`.
- **Dependencies**: CMake, GoogleTest CMake module, project-local targets/functions (`vvl`, `vk_test_framework`, `configure_slang_for_target`, `install_slang_with_target`).
- **Integration role**: Build-system entrypoint that wires stress tests into CI/local test enumeration and packaging.
- **Risks**:
- Android path silently omits stress binary.
- Cross-compilation can break discovery unless `VVL_SKIP_GTEST_DISCOVERY` is set.
- Co-locating runtime output with another target may hide path-related issues if assumptions change.
- **Study notes**:
- Typo in comment (`currenlty`) is harmless but suggests low-maintenance area.
- Useful knob for flaky/non-native environments: `VVL_SKIP_GTEST_DISCOVERY`.

## FILE: `sources/graphics/vulkan-validation-layers/tests/stress/core_performance.cpp`

- **Purpose**: Adds focused performance-regression detectors for timeline semaphore signaling paths in core validation flows.
- **Important symbols/config**:
- `class PerformanceCore : public VkLayerTest`.
- `SignalSemaphoreFromQueueSubmitManyTimes`: submits timeline signal via `Submit2` in loop (`N = 15'000`), then `m_device->Wait()`.
- `SignalSemaphoreFromHostManyTimes`: host-side `semaphore.Signal(i)` loop (`N = 100'000`), then wait.
- Feature/API gates:
- Queue-submit test: `timelineSemaphore`, `synchronization2`, API 1.3.
- Host-signal test: `timelineSemaphore`, API 1.2.
- **Dependencies**: Vulkan core API, project test framework (`layer_validation_tests.h`), wrappers (`vkt::Semaphore`, queue/device helpers).
- **Integration role**: Guardrail against algorithmic complexity regressions (explicitly references historical issues with potential quadratic behavior).
- **Risks**:
- Runtime sensitivity across hardware/drivers can make “performance” tests noisy.
- Fixed loop counts may age poorly as validation behavior changes.
- **Study notes**:
- These tests are not correctness-negative tests; they are throughput/complexity sentinels.
- Comments encode design guidance: test duration should be long enough to expose regressions but not excessively long.

## FILE: `sources/graphics/vulkan-validation-layers/tests/stress/core_stress.cpp`

- **Purpose**: Stresses core validation with high-count `CmdCopyBuffer` regions, including sparse-binding scenarios and multi-memory sparse binding.
- **Important symbols/config**:
- `class StressCore : public VkLayerTest`.
- `BufferCopies`: builds `10,004` copy regions (4 base + 10k repeated), records single large `CmdCopyBuffer`.
- `BufferCopiesSparseBuffer`: requires `sparseBinding`; sparse buffer bound via `QueueBindSparse`; semaphore + submit wait chain.
- `BufferCopiesSparseBuffer2`: sparse buffer split across `memory_chunks_count = 100` separate `VkDeviceMemory` allocations/binds; then 10k+ copies.
- Queue capability gate: skips when no sparse-capable queue family.
- **Dependencies**: Vulkan core copy/sparse APIs, framework wrappers (`vkt::Buffer`, `vkt::DeviceMemory`, `vkt::Fence`, `vkt::Semaphore`), utility helpers (`vku::InitStructHelper`, `vvl::enumerate`).
- **Integration role**: Exercises validator scaling for large region lists and sparse-memory bookkeeping, including synchronization around sparse binding completion.
- **Risks**:
- High memory and command size pressure may expose driver/device limits in constrained environments.
- Repeated in-buffer copies with complex offsets are easy to break if layout assumptions change.
- Sparse queue availability is platform-dependent, so coverage may be skipped frequently.
- **Study notes**:
- Tests emphasize setup realism (explicit sparse bind completion and queue wait) rather than pure microbench.
- Region generation patterns are deterministic and intentionally repetitive to amplify validation-path cost.

## FILE: `sources/graphics/vulkan-validation-layers/tests/stress/gpu_av_stress.cpp`

- **Purpose**: Stress/perf coverage for GPU-Assisted Validation (GPU-AV), especially descriptor indexing instrumentation, loop hoisting behavior, generalized buffer access checks, and buffer-device-address instrumentation overhead.
- **Important symbols/config**:
- `class StressGpuAV : public VkLayerTest` with custom init helpers.
- `InitGpuAvFramework(...)`:
- Enables `VK_VALIDATION_FEATURE_ENABLE_GPU_ASSISTED_EXT` and reserve binding slot.
- Optionally enables layer setting `gpuav_safe_mode=true` (defaulted for tests to avoid crashes).
- Can disable core checks/thread safety via `m_gpuav_disable_core`.
- `InitGpuVUDescriptorIndexing(...)`: sets API 1.2 + `VK_KHR_maintenance4` and multiple descriptor-indexing/nonuniform/shaderInt64 features.
- Test set includes:
- `DescriptorIndexing`, `DescriptorIndexing2`, `DescriptorIndexingPushConstantAccess`, `DescriptorIndexingLoop`, `DescriptorIndexingGeneralBufferOOB`, `BufferDeviceAddress`.
- Many tests dynamically generate large GLSL compute shaders via `std::ostringstream`.
- **Dependencies**: Vulkan validation features extension, descriptor indexing + maintenance4 + BDA feature sets, test helpers (`pipeline_helper.h`, `descriptor_helper.h`, `gpu_av_helper.h`), shader compilation path (`VkShaderObj`).
- **Integration role**: Targets GPU-AV optimizer/instrumentation hot paths and regression-prone complexity points; complements core/sync stress by focusing on shader instrumentation cost.
- **Risks**:
- Highly environment-sensitive (driver/compiler/GPU generation); runtime variance can be large.
- Unsafe mode (`safe_mode=false`) is used in BDA test for speed and could mask safety-related behavior.
- Dynamic shader generation increases maintenance burden and complicates quick triage.
- **Study notes**:
- File documents intent to measure/check optimization opportunities (e.g., loop-hoisting, push-constant access optimization).
- Several tests mostly validate compile/instrument pipeline creation cost rather than deep result verification.

## FILE: `sources/graphics/vulkan-validation-layers/tests/stress/sync_val_stress.cpp`

- **Purpose**: Stresses synchronization validation (syncval) performance under many small transfer+barrier operations, with and without queue-state trimming opportunities.
- **Important symbols/config**:
- `class StressSyncVal : public VkLayerTest` + `InitSyncVal()`.
- Syncval enablement:
- `VK_VALIDATION_FEATURE_ENABLE_SYNCHRONIZATION_VALIDATION_EXT`.
- Layer settings: `syncval_submit_time_validation=true`, `syncval_shader_accesses_heuristic=true`.
- Optional core-check disables via `m_syncval_disable_core`.
- Tests:
- `CopyPagesInSmallChunks`: double-buffered command buffers/fences; waits/reset per page to allow syncval state reset; intended linear scaling.
- `CopyPagesInSmallChunksNoQueueSync`: submits all pages without per-page queue sync; highlights non-linear growth risk.
- Workload constants: `page_count=16`, `page_size=65536`, `copies_per_page=4096`, 16-byte copy increments.
- **Dependencies**: Vulkan sync2 (`VkMemoryBarrier2`), validation features extension, framework wrappers (`vkt::CommandBuffer`, `vkt::Fence`, `vkt::Buffer`), descriptor helper include (not visibly used in shown code).
- **Integration role**: Regression detector for syncval queue-state growth behavior and submit-time validation cost under high operation counts.
- **Risks**:
- Long-running behavior in no-queue-sync scenario can fluctuate by platform and may become CI-host sensitive.
- Test intent is partly diagnostic (“ideally linear complexity”) rather than strict pass/fail perf threshold.
- **Study notes**:
- Comments explicitly contrast two scaling models (linear with trimming vs non-linear without), making this file a useful map for syncval performance architecture limits.

