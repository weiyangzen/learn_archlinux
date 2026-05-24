# Research: sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing_pipeline_positive_nv.cpp

Source group: `group-022149-05d74c40c270`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing_pipeline_positive.cpp`
- **Purpose:** Positive coverage for KHR ray tracing pipeline creation/use paths, especially pipeline libraries, deferred operations, descriptor-buffer/descriptor-template paths, and newer NV cluster/partitioned AS interactions.
- **Important symbols/config:** `PositiveRayTracingPipeline` fixture; heavy use of `vkt::rt::Pipeline`, raw `VkRayTracingPipelineCreateInfoKHR`, `VkRayTracingPipelineInterfaceCreateInfoKHR`, `VkPipelineLibraryCreateInfoKHR`, deferred op APIs, and extension structs (`VkRayTracingPipelineClusterAccelerationStructureCreateInfoNV`, partitioned-AS descriptor writes).
- **Feature/extension gates:** Mix of Vulkan 1.2/1.3 plus targeted requirements (`rayTracingPipeline`, `pipelineCreationCacheControl`, `pipelineLibraryGroupHandles`, `descriptorBuffer`, `clusterAccelerationStructure`, `partitionedAccelerationStructure`, etc.), with explicit extension adds where needed.
- **Dependencies:** Test framework helpers (`layer_validation_tests.h`, `ray_tracing_objects.h`), descriptor helpers, AS blueprints (`BuildOnDeviceTopLevel`), and Vulkan dispatch wrappers (`vk::...`).
- **Integration role:** Prevents false positives in validation when valid-but-complex RT pipeline scenarios are used (library group indexing, capture-replay handle count across linked libraries, deferred completion tracking, descriptor buffer/heap style bindings).
- **Risks/fragility:** Driver capability variance for new NV paths; many tests assume subtle group indexing/layout consistency; deferred-op tests rely on layer behavior that auto-queries result during join; some tests only assert “no error” without output correctness checks.
- **Study notes:** Good reference for how VVL expects shader-group accounting across pipeline libraries and how to wire descriptor-buffer-based RT tracing end-to-end.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing_pipeline_positive_nv.cpp`
- **Purpose:** Minimal positive sanity test for legacy `VK_NV_ray_tracing` pipeline usage.
- **Important symbols/config:** `PositiveRayTracingPipelineNV`, `NvInitFrameworkForRayTracingTest()`, `nv::rt::RayTracingPipelineHelper::OneshotPositiveTest`.
- **Feature/extension gates:** NV initialization path and runtime check on `VkPhysicalDeviceRayTracingPropertiesNV::maxDescriptorSetAccelerationStructures`.
- **Dependencies:** NV-specific helper header `ray_tracing_helper_nv.h` and shared `RayTracingTest` base.
- **Integration role:** Keeps NV-specific validation path alive with a lightweight “known-good” smoke test.
- **Risks/fragility:** Very thin coverage; catches broad regressions but not nuanced NV pipeline state interactions.
- **Study notes:** Use this file as entry point when tracing NV helper behavior; most logic lives in helper class, not in this test body.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing_positive.cpp`
- **Purpose:** Broad positive regression/smoke suite for KHR ray tracing + acceleration-structure APIs, synchronization interactions, build/update flows, serialization, descriptor models, and newer extension integrations.
- **Important symbols/config:** `RayTracingTest::InitFrameworkForRayTracingTest` (central extension/layer-setting bootstrap), `PositiveRayTracing` fixture, recurring `vkt::as::BuildGeometryInfoKHR` and `vkt::rt::Pipeline` workflows, many targeted regression tests (issue-linked cases like #6461, #10621, Vulkan spec VUID lifecycle updates).
- **Feature/extension gates:** Dense matrix across `accelerationStructure`, `bufferDeviceAddress`, `rayQuery`, `rayTracingPipeline`, `accelerationStructureIndirectBuild`, `descriptorBuffer`, `descriptorHeap`, `deviceAddressCommands`, sync2, maintenance extensions, NV cluster/partitioned extensions.
- **Dependencies:** Core framework wrappers for buffers, memory, command buffers, query pools, descriptors, pipeline helpers, math alignment helpers; heavy reliance on AS blueprint factory helpers.
- **Integration role:** Main “valid usage should pass” safety net for VVL RT subsystems; verifies that validator does not over-report on legal synchronization/address-sharing/update patterns and mixed API variants (sync1/sync2, direct/indirect, deferred build, create v1/v2).
- **Risks/fragility:** Large suite with hardware/driver sensitivity and frequent `MockICD` skips; some tests intentionally exercise edge legality (shared memory/address aliasing) and may be brittle if helper internals change; several tests validate non-crash/no-error rather than semantic rendering output.
- **Study notes:** Key file for understanding VVL’s expected object-lifetime tracking around AS builds and scratch buffers; also documents historical false-positive roots via extensive inline comments.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing_spheres.cpp`
- **Purpose:** Negative validation coverage for NV ray-tracing linear swept spheres and spheres geometry data VUIDs (stride, format, indexing mode/type, address validity, and feature enablement).
- **Important symbols/config:** `NegativeRayTracingSpheres` fixture; per-test `m_errorMonitor->SetDesiredError(...)` with explicit VUID strings; geometry type toggles via `vkt::as::GeometryKHR::Type::{Spheres,LSSpheres}` and geometry mutators like `SetSpheresVertexStride`, `SetLSSpheresIndexType`, address-zero/null setters.
- **Feature/extension gates:** Requires `VK_NV_RAY_TRACING_LINEAR_SWEPT_SPHERES_EXTENSION_NAME` plus `spheres`/`linearSweptSpheres` features; some tests add `indexTypeUint8` for invalid-index-type checks; host-path tests require `accelerationStructureHostCommands`.
- **Dependencies:** Shared RT test framework and AS blueprint utilities; relies on format property queries to ensure hardcoded invalid formats are truly invalid on current device.
- **Integration role:** Anchors exact VUID behavior for new geometry data structs and host/device build variants, reducing regressions in parameter-validation logic.
- **Risks/fragility:** Duplicate `AddRequiredFeature(vkt::Feature::bufferDeviceAddress)` appears repeatedly (harmless but noisy); multiple expected-error tests can be brittle if validator error ordering/count changes.
- **Study notes:** Useful map from invalid geometry-field combinations to expected VUIDs; strongest source when auditing NV spheres validation rules.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing_spheres_positive.cpp`
- **Purpose:** Positive companion for NV spheres/LSSpheres geometry: confirms legal host/device build configurations pass without validation errors.
- **Important symbols/config:** `PositiveRayTracingSpheres` fixture; host builds via `BuildGeometryInfoSimpleOnHostBottomLevel`; device builds via `BuildGeometryInfoSimpleOnDeviceBottomLevel`; explicit valid variants for index types (`UINT16`, `UINT32`, `NONE_KHR` with zero address), indexing mode, and stride.
- **Feature/extension gates:** Same core requirements as negative suite (`spheres`, `linearSweptSpheres`, AS, BDA, rayQuery, NV extension), with host-command feature for host tests.
- **Dependencies:** Shared RT objects/framework headers and feature requirement helpers.
- **Integration role:** Ensures validator accepts valid spheres/LSSpheres setups and complements the negative VUID-focused suite to avoid overfitting to rejection paths.
- **Risks/fragility:** Mostly no-result assertions (success implied by no validation error), so functional geometry correctness is out of scope.
- **Study notes:** Fast reference for “known-good” parameter combinations to pair against negative tests when triaging spheres-related validation failures.

