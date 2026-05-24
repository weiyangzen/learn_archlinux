# Research: sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing_micromap_positive.cpp

Source group: `group-022147-bc5252a7204e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/query.cpp`
### Purpose
Negative (validation-failure) unit coverage for Vulkan query APIs in VVL. It intentionally records invalid usage and asserts specific VUIDs via `m_errorMonitor`.

### Important symbols / configuration
- `class NegativeQuery : public QueryTest`
- Test harness patterns:
  - `AddRequiredExtensions(...)`, `AddRequiredFeature(...)`, `SetTargetApiVersion(...)`, `RETURN_IF_SKIP(Init())`
  - `m_errorMonitor->SetDesiredError("VUID-...")` + `VerifyFound()`
- Heavy focus areas:
  - Performance queries (`VK_KHR_performance_query`): lock lifecycle, pass indices, queue-family matching, invalid result flags/stride.
  - Host reset (`VK_EXT_host_query_reset` / core 1.2): feature gating, ranges, wrong device/handle.
  - Query pool lifecycle/in-use destruction and invalid handles.
  - Render pass / dynamic rendering scope constraints for begin/end query and timestamp writes.
  - Indexed query paths (`CmdBegin/EndQueryIndexedEXT`) for transform feedback and primitives-generated queries.
  - Mesh shader query feature gating (`meshShaderQueries`), pipeline statistics constraints.
- Shared helper usage:
  - `vkt::QueryPool`, `vkt::Buffer`, `vkt::CommandBuffer`, `CreatePipelineHelper`
  - queue-family counter enumeration via `vk::EnumeratePhysicalDeviceQueueFamilyPerformanceQueryCountersKHR`

### Dependencies
- VVL test framework headers: `layer_validation_tests.h`, `pipeline_helper.h`, `cast_utils.h`
- Vulkan core + many extensions (`KHR_performance_query`, `EXT_host_query_reset`, `KHR_dynamic_rendering`, `EXT_transform_feedback`, `EXT_primitives_generated_query`, `EXT_mesh_shader`, `KHR_video_queue`, etc.)
- Device capability checks and skips (`IsPlatformMockICD`, queue-family/property introspection)

### Integration role
Acts as regression and spec-conformance guardrail for the query validation layer. Each test maps to concrete spec rules (VUID strings), helping catch validation regressions when layer logic changes.

### Risks / gaps
- High hardware/driver variability; many conditional skips reduce universal execution.
- Large monolithic file may hide duplicate setup patterns and make maintenance harder.
- Tight coupling to exact VUID text; spec churn can cause brittle failures.
- Some tests rely on multi-pass performance counters or special queue families, limiting coverage on minimal platforms.

### Study notes
- This file is best read by feature cluster (performance queries, host reset, render-pass scope, indexed queries, mesh/primitives).
- Track repeated setup motifs to extract reusable fixtures in future refactors.
- VUID strings provide a direct map into spec clauses for deeper debugging.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/query_positive.cpp`
### Purpose
Positive (no-validation-error) coverage for valid query workflows, complementing `query.cpp`.

### Important symbols / configuration
- `class PositiveQuery : public QueryTest`
- `QueryTest::HasZeroTimestampValidBits()` utility gates timestamp tests.
- Valid scenarios include:
  - Query begin/end inside and outside render pass where allowed.
  - Reset/use across different command buffers.
  - Secondary-command-buffer query execution/copy flows.
  - Correct performance query flow: counter/pass discovery, profiling lock, pass-by-pass submits, result fetch.
  - Host query reset success path.
  - Maintenance9 `VK_QUERY_POOL_CREATE_RESET_BIT_KHR` behavior.
  - Valid stride/availability combinations for `vkGetQueryPoolResults`.

### Dependencies
- Same VVL test framework (`layer_validation_tests.h`, `pipeline_helper.h`)
- Query-related Vulkan features/extensions, conditionally enabled per test.

### Integration role
Ensures validation does not over-report errors on legal usage patterns; serves as anti-regression for false positives.

### Risks / gaps
- Some tests skip under TSAN or hardware constraints, so CI signal depends on environment diversity.
- Positive tests often stop at “no validation error”, not deep semantic result checks.

### Study notes
- Pair each positive case with corresponding negative tests to understand rule boundaries.
- Performance-query positives demonstrate canonical lock/pass sequencing for reference.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing_micromap.cpp`
### Purpose
Negative validation tests for opacity micromap creation feature gating.

### Important symbols / configuration
- `class NegativeRayTracingMicromap : public RayTracingTest`
- `FeatureDisableEXT`: creating micromap without micromap feature expects `VUID-vkCreateMicromapEXT-micromap-07430`.
- `CaptureReplayFeatureDisableEXT`: non-zero `deviceAddress` without capture-replay feature expects `VUID-vkCreateMicromapEXT-deviceAddress-07431`.
- Uses minimal `VkMicromapCreateInfoEXT` + storage buffer setup.

### Dependencies
- Extensions/features: `VK_KHR_acceleration_structure`, `VK_EXT_opacity_micromap`, and specific feature bits (`accelerationStructure`, `micromap`).
- Ray tracing test base (`RayTracingTest`) and VVL error monitor.

### Integration role
Covers feature-bit and create-info validation paths for micromap object creation before more complex build/use paths.

### Risks / gaps
- Narrow scope: only create-time negatives, not build-command invalid permutations.
- Assumes extension availability for test entry; platform support may limit run frequency.

### Study notes
- Good starting point for micromap VUID mapping; extend with command/build-time negatives for fuller coverage.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing_micromap_positive.cpp`
### Purpose
End-to-end positive path for `VK_EXT_opacity_micromap`: build micromap, attach it to BLAS geometry, then build BLAS/TLAS successfully.

### Important symbols / configuration
- `class PositiveRayTracingMicromap : public RayTracingTest`
- `BasicEXT` workflow:
  - Enables sync2 + opacity micromap + ray tracing/AS/device-address features.
  - Builds micromap input data (`VkMicromapTriangleEXT`, index/data regions in mapped buffer).
  - Queries sizes with `vk::GetMicromapBuildSizesEXT`, creates micromap, records `vk::CmdBuildMicromapsEXT`.
  - Inserts sync barriers from micromap build to AS build.
  - Creates triangle geometry with `VkAccelerationStructureTrianglesOpacityMicromapEXT` in `pNext`.
  - Builds BLAS then TLAS with proper scratch/address resources.
  - Destroys AS and micromap handles cleanly.

### Dependencies
- Ray tracing infrastructure (`RayTracingTest`), descriptor/test framework helpers.
- Extensions/features: `VK_EXT_opacity_micromap`, `VK_KHR_acceleration_structure`, `VK_KHR_synchronization2`, plus relevant feature toggles (`micromapHostCommands`, etc.).
- Non-mock ICD requirement (`IsPlatformMockICD()` skip).

### Integration role
Serves as canonical “known-good” integration path across micromap build + AS build validation logic, protecting against false positives in complex ray tracing object chains.

### Risks / gaps
- Complex and resource-heavy; sensitive to driver quirks and memory/address assumptions.
- Uses hardcoded buffer sizing/offset conventions (pragmatic for test, less general).
- Primarily validates “no layer error,” not rendered correctness.

### Study notes
- Valuable reference for correct object/data wiring (`pNext` micromap attachment, barriers, scratch/device address usage).
- Useful template for future micromap regression cases (both positive and targeted negative variants).

