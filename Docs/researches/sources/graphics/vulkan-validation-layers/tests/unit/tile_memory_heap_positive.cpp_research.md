# Research: sources/graphics/vulkan-validation-layers/tests/unit/tile_memory_heap_positive.cpp

Source group: `group-022163-e517883cc1f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/tensor.cpp`

- **Purpose**: Large negative test suite for `VK_ARM_tensors` validation, covering tensor creation, memory binding, views, descriptor interactions, copy commands, synchronization barriers, shader/SPIR-V rules, and destruction/lifetime rules.
- **Important symbols/config**: `NegativeTensor : TensorTest`, heavy use of `InitBasicTensor()`, `DefaultDesc()`, `DefaultCreateInfo()`, `m_errorMonitor->SetDesiredError(...)`, many VUID-specific assertions (notably `0968x`, `097xx`, `099xx` series). Uses feature/extension gates (`descriptorBuffer*`, `shaderTensorAccess`, `synchronization2`, `protectedMemory`, external memory extensions, etc.).
- **Dependencies**: Vulkan core + ARM tensor structs, test framework wrappers (`vkt::Tensor`, `vkt::TensorView`, `vkt::DeviceMemory`, command buffer helpers), shader/pipeline helpers, data-graph shader generators.
- **Integration role**: Canonical regression coverage for validation-layer tensor rules; maps concrete invalid API patterns to exact VUID emissions and runtime SPIR-V checks.
- **Risks**: High device/driver variability (many `GTEST_SKIP` branches), potential brittleness from exact VUID message expectations, and platform conditionals (MockICD/external handle support) can reduce execution coverage in CI environments.
- **Study notes**: Best read by domains: create-time invariants -> bind rules -> view/descriptor rules -> copy rules -> sync barriers -> shader validation. This file effectively documents expected invalid behavior for the extension.

## `sources/graphics/vulkan-validation-layers/tests/unit/tensor_positive.cpp`

- **Purpose**: Positive/control tests for `VK_ARM_tensors`, plus shared `TensorTest` setup/default object builders used by both positive and negative suites.
- **Important symbols/config**: `TensorTest::InitBasicTensor()`, `DefaultDesc()`, `TensorShaderDesc()`, `DefaultCreateInfo()`, `PositiveTensor`. Valid flows for protected memory, descriptor capture/replay, GLSL/SPIR-V dispatch, update-after-bind, and null descriptors (with robustness2).
- **Dependencies**: Same framework/test helpers as negative tensor tests (`layer_validation_tests`, `pipeline_helper`, `data_graph_objects`).
- **Integration role**: Guards against false positives from validation layers and provides reusable baseline tensor descriptors/configs used across tensor tests.
- **Risks**: `DefaultDesc()`/`DefaultCreateInfo()` use static locals; mutation by callers can create subtle coupling if reused carelessly. Feature gating must stay aligned with spec evolution.
- **Study notes**: This file defines the “known-good” tensor paths; compare directly with `tensor.cpp` to understand each invalid variant.

## `sources/graphics/vulkan-validation-layers/tests/unit/threading.cpp`

- **Purpose**: Negative thread-safety tests (`GTEST_IS_THREADSAFE`) that intentionally trigger object access collisions.
- **Important symbols/config**: `NegativeThreading : VkLayerTest`, `ThreadTestData`, helper thread functions (`AddToCommandBuffer`, `UpdateDescriptor`), bailout control via `m_errorMonitor->SetBailout`.
- **Dependencies**: Thread helper utilities and descriptor helpers from test framework; standard `std::thread`.
- **Integration role**: Validates the threading layer reports “THREADING ERROR” for concurrent unsafe access to command buffers/descriptor sets.
- **Risks**: Timing-sensitive and potentially flaky under slow/fast environments; MockICD skips reduce coverage.
- **Study notes**: Pattern is “one safe parallel phase” followed by intentionally unsafe parallel phase to ensure real collision detection.

## `sources/graphics/vulkan-validation-layers/tests/unit/threading_positive.cpp`

- **Purpose**: Positive thread-safety scenarios where concurrent behavior should be accepted or handled correctly.
- **Important symbols/config**: `PositiveThreading`, tests for display object tracking, descriptor update-after-bind and update-unused-while-pending non-collision behavior, null-handle fence destroys, queue concurrency, repeated `GetPhysicalDeviceFeatures`, internally synchronized queues.
- **Dependencies**: Same threading/descriptor helpers; multiple extension/feature gates (`descriptor indexing`, `debug utils`, `internally synchronized queues`).
- **Integration role**: Prevents over-reporting by thread validation and protects regressions around allowed concurrent API usage.
- **Risks**: Some tests are stress/timing-heavy (`count=10000`, repeated loops, multithreaded race windows); environment sensitivity can impact reproducibility and runtime.
- **Study notes**: Complements `threading.cpp`: same concurrency surfaces, opposite expectation (no threading errors, except intentional non-threading VUIDs in object-use tests).

## `sources/graphics/vulkan-validation-layers/tests/unit/tile_memory_heap.cpp`

- **Purpose**: Negative validation coverage for `VK_QCOM_tile_memory_heap` and related interactions (dynamic rendering, render pass, descriptors, binding rules).
- **Important symbols/config**: `NegativeTileMemoryHeap : TileMemoryHeapTest`; tests for feature-not-enabled paths, invalid usage flags, bad size/alignment binds, mismatched command-buffer tile memory, illegal resolve attachment use, tile property oversize queries, descriptor-backed compute misuse with tile memory resources.
- **Dependencies**: Vulkan + QCOM extension structs, pipeline/render-pass helpers, memory type selection via physical device helpers, `AlignToMultiple` utility.
- **Integration role**: Encodes VUID behavior for tile-memory-specific constraints and cross-feature integration points (framebuffer/rendering/dispatch).
- **Risks**: Strong hardware dependency on availability/behavior of tile-memory heaps; many conditional skips if eligible memory types/resources are absent.
- **Study notes**: Key concept is command-buffer tile-memory binding consistency: resource-backed tile memory and CB-bound tile memory must agree during execution.

## `sources/graphics/vulkan-validation-layers/tests/unit/tile_memory_heap_positive.cpp`

- **Purpose**: Positive/control tests for valid `VK_QCOM_tile_memory_heap` usage in compute dispatch and null tile-memory bind behavior.
- **Important symbols/config**: `PositiveTileMemoryHeap`; `BasicBuffer` validates creating/binding tile-memory buffer then `CmdBindTileMemoryQCOM` + dispatch; `NullTileMemoryBind` confirms `CmdBindTileMemoryQCOM(..., nullptr)` path.
- **Dependencies**: Tile-memory feature/extension + compute pipeline helper.
- **Integration role**: Confirms the layer allows legal tile-memory flows and does not over-flag null bind usage.
- **Risks**: Requires actual tile-memory-capable heap/type discovery; otherwise skipped.
- **Study notes**: Minimal “golden path” counterpart to negative tile-memory tests; useful baseline for debugging failures in the larger negative suite.

