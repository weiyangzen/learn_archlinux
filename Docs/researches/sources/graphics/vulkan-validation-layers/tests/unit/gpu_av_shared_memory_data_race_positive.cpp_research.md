# Research: sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_shared_memory_data_race_positive.cpp

Source group: `group-022135-38406c536e8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_shader_sanitizer_positive.cpp`
- **Purpose:** Positive coverage for GPU-AV shader sanitizer paths, ensuring safe/guarded shader patterns do not trigger sanitizer errors.
- **Important symbols/config:**
  - `GpuAVGpuAVShaderSanitizer::InitCoopMatFp16()` gates tests on Vulkan 1.3 + cooperative matrix/vulkan memory model/fp16 features and checks 16x16 fp16 subgroup property.
  - `CoopMatAlignmentTest(...)` runs a compute pipeline with payload/param SSBOs and optionally expects `VUID-RuntimeSpirv-OpCooperativeMatrixLoadKHR-08986`.
  - `SimpleZeroComputeTest(...)` is the core harness for quick compute execution from GLSL/ASM.
- **Dependencies:** `layer_validation_tests`, `pipeline_helper`, `descriptor_helper`, `cooperative_matrix_helper`, `shader_helper`; heavy reliance on framework buffer/descriptor utilities.
- **Integration role:** Exercises sanitizer handling for divide/mod/pow/atan/min/max/image gather/cooperative matrix/BDA alignment cases; acts as “no false positive” companion to negative sanitizer suites.
- **Risks:** Feature/property gating can skip large portions on some drivers; expected-error matching is string/VUID-sensitive; cooperative matrix behavior is hardware-capability dependent.
- **Study notes:** Compare paired negative sanitizer tests to understand exact instrumentation boundaries for arithmetic-domain checks and cooperative matrix alignment checks.

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_shared_memory_data_race.cpp`
- **Purpose:** Negative tests for shared-workgroup-memory race detection in GPU-AV.
- **Important symbols/config:**
  - `NegativeGpuAVSharedMemoryDataRace::TestHelper(...)` sets expected error count/message (`SharedMemoryDataRace` by default).
  - `TestHelperRegex(...)` validates rich diagnostic text (offender op kind, debug line text, “same instruction” wording).
  - Covers GLSL/SPIR-V ASM/Slang, scalar/array/struct/vector/atomics, cooperative matrix subgroup/workgroup scopes, debug info paths.
- **Dependencies:** Base fixture `GpuAVSharedMemoryDataRaceTest` (init in positive file), `CooperativeMatrixHelper`, shader/pipeline helpers, Slang support check.
- **Integration role:** Validates detector correctness, message content quality, and SPIR-V source/debug mapping for race reports.
- **Risks:** Race detection order is nondeterministic; regex assertions are brittle to wording changes; capability-gated tests may skip frequently.
- **Study notes:** Especially useful for understanding error taxonomy (`RaceOnStore`, `RaceOnLoadStoreVsAtomic`) and how instrumentation tracks “other access” instruction metadata.

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_shared_memory_data_race_positive.cpp`
- **Purpose:** Positive counterpart for shared-memory race logic; verifies synchronized/disjoint patterns are accepted.
- **Important symbols/config:**
  - `GpuAVSharedMemoryDataRaceTest::InitSharedMemoryDataRace(...)` sets layer setting `duplicate_message_limit`.
  - `PositiveGpuAVSharedMemoryDataRace::TestHelper(...)` initializes GPU-AV and executes shaders without expecting errors.
  - Coverage includes barriers, disjoint accesses, Slang entry-point scenarios, long vectors, cooperative matrix subgroup/workgroup disjoint/synchronized cases.
- **Dependencies:** Same framework helpers + cooperative matrix helper; relies on feature/extension checks for advanced cases.
- **Integration role:** Guards against over-reporting regressions in race detector and cooperative-matrix-aware race analysis.
- **Risks:** Many tests rely on subtle “disjointness” math; future instrumentation changes could reclassify accesses; high skip probability on limited devices.
- **Study notes:** Read side-by-side with the negative file to see what exact synchronization patterns are treated as sufficient.

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_spirv.cpp`
- **Purpose:** Negative SPIR-V instrumentation regression test file (currently only a disabled case).
- **Important symbols/config:** `DISABLED_LoopHeaderPhi` captures a known issue around injecting checks in loop-header blocks containing `OpPhi` (`issue #7462`), using hand-written SPIR-V compute.
- **Dependencies:** Standard GPU-AV test framework + compute pipeline helper/descriptors.
- **Integration role:** Historical regression anchor documenting a hard CFG/SSA instrumentation edge case.
- **Risks:** Disabled tests can rot; no active CI protection for this path until re-enabled.
- **Study notes:** Useful reference for control-flow shape that stresses SPIR-V rewriting legality around `OpLoopMerge`/backedges.

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_spirv_positive.cpp`
- **Purpose:** Positive SPIR-V instrumentation tests for tricky CFG and capability scenarios.
- **Important symbols/config:**
  - `LoopPhi` and `LoopHeaderPhi` validate safe instrumentation with self-referential/backedge `OpPhi` loop patterns.
  - `VulkanMemoryModelDeviceScope` checks support with `VulkanMemoryModel` + `PhysicalStorageBufferAddresses`.
  - `FindMultipleStores` targets instrumentation scanning when multiple `OpStore` exist near function start.
- **Dependencies:** GPU-AV framework, graphics/compute pipeline helpers, raw ASM modules.
- **Integration role:** Confirms prior SPIR-V instrumentation bugs are fixed without introducing runtime validation failures.
- **Risks:** Hand-written SPIR-V is sensitive to tooling/parser behavior; these tests assume stable shader execution semantics across drivers.
- **Study notes:** Good minimal corpus for understanding internal pass assumptions about block insertion and instruction discovery.

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_vertex_attribute_fetch.cpp`
- **Purpose:** Negative tests for GPU-AV vertex/index/instance fetch out-of-bounds detection.
- **Important symbols/config:**
  - Uses expected VUIDs like `...-02721` (vertex/instance index) and `...-08798` (index buffer bounds/robustness).
  - Broad API surface: direct draws, indirect draws, multi-draw, uint8/16/32 index types, shader object path, secondary command buffers, debug labels, dynamic vertex input/divisor.
- **Dependencies:** `layer_validation_tests`, `pipeline_helper`, `buffer_helper`, render target helpers, optional extensions/features for each path.
- **Integration role:** Core regression suite for vertex attribute fetch instrumentation and message context (including label stack text).
- **Risks:** Message-count expectations can be order-sensitive; extension-heavy tests may skip; debug-label regex matching is brittle to formatting changes.
- **Study notes:** Strong reference for how GPU-AV computes effective vertex/instance indices under offsets/divisors/dynamic state.

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_vertex_attribute_fetch_positive.cpp`
- **Purpose:** Positive tests preventing false positives in vertex attribute fetch validation.
- **Important symbols/config:**
  - `IndirectDrawZeroStride` verifies stride-0 interpretation.
  - `NoVertexInput` / `NoVertexInputWithBuiltin` cover pipelines where VS declares outputs/builtins but does not consume vertex input.
- **Dependencies:** Same GPU-AV graphics test framework plus shader helper.
- **Integration role:** Protects against over-eager fetch instrumentation in edge pipelines with effectively unused vertex input.
- **Risks:** Subtle dependence on shader interface analysis (declared vs actually used inputs); spec/implementation interpretation shifts could affect outcomes.
- **Study notes:** Pair with negative vertex-fetch tests to understand when declared bindings should be ignored by runtime fetch checks.

## `sources/graphics/vulkan-validation-layers/tests/unit/gpu_dump.cpp`
- **Purpose:** Tests GPU dump diagnostics for descriptor-buffer/descriptor-heap/copy-memory-indirect paths.
- **Important symbols/config:**
  - Global layer settings (`kAllDumpSettings`) enable dump categories: DGC, copy-memory-indirect, descriptors.
  - `NegativeGpuDump::InitDescriptorBuffer()` and `InitDescriptorHeap()` configure feature/extension prerequisites and query properties.
  - Extensive descriptor heap mapping-source coverage (`CONSTANT_OFFSET`, `PUSH_INDEX`, `INDIRECT_INDEX`, `INDIRECT_INDEX_ARRAY`, `PUSH_ADDRESS`, etc.) with expected warnings/info like `GPU-DUMP`, `OUT OF BOUNDS`, `MISALIGNED`, `RESERVE RANGE`.
- **Dependencies:** Core test framework + descriptor/pipeline helpers + generated function pointers + heap/buffer device address support.
- **Integration role:** Validates observability/diagnostic quality for advanced descriptor models and indirect addressing.
- **Risks:** Highly platform/feature dependent; many skips by property constraints; warning-text checks are fragile; one path remains `DISABLED` (`DeviceCopy`).
- **Study notes:** This file is a dense map of descriptor-heap mapping semantics and alignment/reserved-range failure modes exposed through GPU dump instrumentation.

