# Research: sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_ray_tracing.cpp

Source group: `group-022133-1e0589b3385d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/gpu_av_ray_tracing.cpp`

**Purpose**
- Defines `NegativeGpuAVRayTracing` GPU-assisted validation (GPU-AV) negative tests for Vulkan ray tracing.
- Verifies runtime shader validation and acceleration-structure build validation by provoking known-invalid behavior and asserting specific VUID/error messages.
- Focuses on safety/robustness paths: descriptor indexing OOB, invalid AS references, illegal `traceRay` flags/parameters, invalid geometry/index/vertex/AABB updates.

**Important symbols and configuration**
- `class NegativeGpuAVRayTracing : public GpuAVRayTracingTest {}` is the test fixture.
- Common setup pattern:
  - `SetTargetApiVersion(...)`
  - `AddRequiredExtensions(...)`
  - `AddRequiredFeature(...)`
  - `InitFrameworkForRayTracingTest(...)` or `InitGpuAvFramework()`
  - `CanEnableGpuAV(*this)` gate + `InitState()`
- Core helpers/types used repeatedly:
  - `vkt::rt::Pipeline` (shader stages, descriptor layouts/sets, SBT, trace commands)
  - `vkt::as::BuildGeometryInfoKHR` and `vkt::as::blueprint::*` (BLAS/TLAS creation/build)
  - `vkt::Buffer` for host-visible setup and mutation of test data
  - `m_errorMonitor->SetDesiredError(...) / SetDesiredErrorRegex(...) / VerifyFound()`
- Shader sources are inline GLSL/Slang strings; tests intentionally feed invalid runtime values from mapped buffers.

**Dependencies**
- Vulkan ValidationLayers unit-test framework headers: `layer_validation_tests.h`, `descriptor_helper.h`, `ray_tracing_objects.h`, `gpu_av_helper.h`.
- Vulkan utility: `vk_format_utils.h`; math helpers.
- Vulkan RT feature set and many optional features/extensions (`rayTracingPipeline`, `accelerationStructure`, `maintenance4`, descriptor indexing flags, indirect trace variants, GPL/pipeline library handles, etc.).

**Integration role**
- Acts as a conformance/regression suite for GPU-AV ray tracing instrumentation and AS validation logic.
- Bridges multiple validation domains in one file:
  - Ray dispatch limits and indirect dispatch checks.
  - Descriptor array OOB/uninitialized use across raygen/miss/closest-hit and GPL/library scenarios.
  - BLAS/TLAS reference integrity and build ordering/lifetime hazards.
  - Build/update invariants for index/vertex/AABB data consistency.
  - Runtime SPIR-V ray-tracing semantic checks (`OpTraceRayKHR`, `OpReportIntersectionKHR`).

**Risks / maintenance concerns**
- Hardware/driver fragility: some tests are explicitly `DISABLED_` due to likely driver crash or known issue.
- High feature matrix means frequent skips and environment-dependent behavior.
- Large inline shader/test body increases maintenance cost and makes subtle VUID expectation drift likely when spec/validation text changes.
- Several tests assert exact error text fragments/regex; brittle against diagnostic wording changes.
- One expected string appears as `UID-vkCmdBuildAccelerationStructuresKHR-pInfos-12281` (missing `V`), worth checking for typo sensitivity.

**Study notes**
- The file is organized by invalidity class; reading by test family is faster than top-to-bottom:
  - Descriptor indexing OOB/uninitialized (`ArrayOOB...`).
  - Invalid BLAS/TLAS references (`InvalidBlasReference...`, `TLASinBLASlist`).
  - Geometry/index/vertex/AABB update invariants (`OutOfBoundsIndex...`, `InvalidIndexBufferUpdate...`, `VertexBufferUpdate...`, `AabbStatusUpdate`).
  - Runtime `traceRay/reportIntersection` semantic checks (`OpTraceRay...`, `OpReportIntersection...`).
- Reusable test idiom: mutate mapped buffer between submissions to test multiple failure modes without rebuilding pipeline.
- Debug storage buffers (`InterlockedAdd`) are used to prove execution path (hit vs miss) after invalid build scenarios.

