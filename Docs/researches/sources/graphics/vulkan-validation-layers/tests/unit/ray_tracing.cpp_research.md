# Research: sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing.cpp/chunk-c43977062898-00001-of-00002_research.md` |
| 2 | 262144-301644 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing.cpp/chunk-c43977062898-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c43977062898-00001-of-00002`

## `sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing.cpp` (chunk 1/2)

### Purpose
- Negative test suite for Vulkan ray-tracing validation (`TEST_F(NegativeRayTracing, ...)`).
- Verifies that invalid API usage triggers expected validation IDs (VUIDs) across KHR/NV ray-tracing paths.
- Acts as a regression harness for validation-layer behavior, including extension/feature gating and memory/address tracking.

### Important symbols and configuration
- `class NegativeRayTracing : public RayTracingTest {}`: shared fixture for ray-tracing-specific setup.
- `binom<T>(n, k)`: local constexpr utility used to count expected overlap-pair errors.
- Core test control pattern:
  - `SetTargetApiVersion(...)`
  - `AddRequiredExtensions(...)` / `AddOptionalExtensions(...)`
  - `AddRequiredFeature(...)`
  - `RETURN_IF_SKIP(...)`
  - `m_errorMonitor->SetDesiredError(...)` / `SetAllowedFailureMsg(...)` / `VerifyFound()`
- Heavy use of helper wrappers:
  - `vkt::as::blueprint::*` for BLAS/TLAS/geometry/build setups.
  - `vkt::rt::Pipeline` and SBT helpers for trace-rays validation.
  - `vku::InitStructHelper()` for Vulkan struct initialization.

### Dependencies
- Includes:
  - `../framework/layer_validation_tests.h`
  - `../framework/ray_tracing_objects.h`
  - `../framework/descriptor_helper.h`
  - `../framework/shader_helper.h`
  - `../layers/utils/math_utils.h`
- Depends on Vulkan extension/feature matrices, especially:
  - `VK_KHR_acceleration_structure`, `VK_KHR_ray_tracing_pipeline`, `VK_KHR_ray_query`
  - `VK_KHR_synchronization2`, maintenance extensions
  - NV partitioned/cluster acceleration structure extensions in later tests.

### Integration role
- This file is a major validation-layer conformance source for ray-tracing error paths.
- Covers multiple subsystems in one suite:
  - Sync barriers/events with AS access masks/stages.
  - Descriptor limits and update-after-bind limits for AS descriptors.
  - AS create/copy/build/query host+device paths.
  - Trace rays (direct/indirect/indirect2), SBT alignment/usage/address checks.
  - Device-address lifetime/mapping edge cases (same-address buffers, destroyed memory).
  - Advanced NV partitioned and cluster acceleration structure command validation.
- Includes disabled tests tied to open issues, documenting known coverage gaps.

### Risks and fragility points
- High environment sensitivity:
  - Many tests skip for unsupported features/extensions or MockICD behavior.
  - Property-dependent branches (`max*` limits, stride/alignment values) can alter paths.
- Some checks intentionally use `SetAllowedFailureMsg`, reducing strictness when emitted VUIDs vary by implementation/order.
- Address aliasing tests rely on identical device addresses for buffers bound to same memory; not universally stable.
- Multiple tests validate overlapping-memory detection where validation may report only subset overlaps by design.

### Study notes
- Treat this as VUID-driven specification coverage: each test maps to one or more explicit VUIDs.
- The chunk is partial (`chunk 1/2`) and ends mid-test (`ClusterAccelerationStructureMoveObjectsStatelessValidation`); full thematic coverage requires chunk 2.
- Useful reading strategy:
  - Group tests by API family (`CmdBuild*`, `Copy*`, `TraceRays*`, `WriteAccelerationStructuresProperties*`, NV partitioned/cluster).
  - Track reusable failure motifs: bad feature enablement, bad usage flags, bad alignment, null/invalid device address, destroyed/unbound memory, overlap hazards.

### Chunk 2: `chunk-c43977062898-00002-of-00002`

## `sources/graphics/vulkan-validation-layers/tests/unit/ray_tracing.cpp` (chunk `c43977062898-00002-of-00002`)

**Purpose**
- This chunk is a dense set of **negative unit tests** for Vulkan ray tracing validation, focused on:
  - `VK_NV_cluster_acceleration_structure`
  - descriptor-buffer/descriptor-heap interactions with acceleration structures
  - acceleration-structure build range alignment rules
  - object lifetime/use-after-destroy cases (buffers backing AS and SBT/device addresses)
  - newer “create info v2 + device address commands” AS paths

**Important symbols and configuration**
- Test fixture: `TEST_F(NegativeRayTracing, ...)`
- Common setup pattern:
  - `SetTargetApiVersion(...)`
  - `AddRequiredExtensions(...)`
  - `AddRequiredFeature(...)`
  - `InitFrameworkForRayTracingTest()` + `InitState()`
- Validation assertion mechanism:
  - `m_errorMonitor->SetDesiredError("VUID-...")`
  - `m_errorMonitor->VerifyFound()`
- Heavy use of Vulkan test helpers/wrappers:
  - `vku::InitStructHelper()`
  - `vkt::Buffer`, `vkt::PipelineLayout`, `VkShaderObj`
  - `vkt::as::BuildGeometryInfoKHR`, `vkt::as::blueprint::*`
  - `vkt::rt::Pipeline`, `TraceRaysSbt`
- Key API calls under test:
  - `vk::GetClusterAccelerationStructureBuildSizesNV`
  - `vk::CmdBuildClusterAccelerationStructureIndirectNV`
  - `vk::GetDescriptorEXT`, `vk::WriteResourceDescriptorsEXT`
  - `vk::CmdBuildAccelerationStructuresKHR`
  - `vk::CmdCopyAccelerationStructureKHR`
  - `vk::CmdCopyAccelerationStructureToMemoryKHR`
  - `vk::CmdTraceRaysKHR`, queue submit validation

**Dependencies**
- Vulkan extensions/features in this chunk include:
  - `VK_NV_CLUSTER_ACCELERATION_STRUCTURE_EXTENSION_NAME`
  - `VK_EXT_DESCRIPTOR_BUFFER_EXTENSION_NAME`
  - `VK_EXT_DESCRIPTOR_HEAP_EXTENSION_NAME`
  - `VK_KHR_DEVICE_ADDRESS_COMMANDS_EXTENSION_NAME`
  - Ray tracing + acceleration structure + BDA + ray query feature set
- Depends on validation layer VUID mapping stability and helper abstractions from the test framework.

**Integration role**
- Guards spec conformance for many edge/error paths that are easy to regress:
  - struct `sType`/`pNext`/enum validation
  - union-member pointer requirements gated by op type
  - buffer usage/size/address constraints in indirect cluster-AS builds
  - descriptor APIs rejecting non-AS addresses
  - alignment of `primitiveOffset`/`transformOffset`
  - detection of destroyed backing memory used by AS or trace SBT paths

**Risks / fragility**
- High brittleness to spec churn: VUID IDs and exact expected failures may change.
- Environment sensitivity:
  - Requires uncommon features/extensions (especially NV cluster AS, descriptor heap/buffer variants, device address commands).
  - Some tests may skip widely depending on driver support.
- Potential typo/quality signal: comments contain misspellings (“underyling”, “enought”), not functional but indicates copy/edit noise.
- A few tests allow extra failures (`SetAllowedFailureMsg`), which can mask secondary regressions if overused.

**Study notes**
- The chunk shows a repeatable negative-test recipe: construct minimally valid object graph, flip one field/resource property, assert exact VUID.
- For cluster AS indirect command validation, focus on these dimensions:
  - `opMode` (implicit vs explicit destinations)
  - required pointer member for each op type
  - usage flags of scratch/count/destination buffers
  - capacity checks (`buildScratchSize`, `accelerationStructureSize`)
  - pipeline state interaction (`CmdBindPipeline` + command legality)
- For lifetime validation, note two distinct patterns:
  - destroy backing buffer after AS creation then issue AS commands
  - record commands using addresses/SBT, destroy resource before submit, expect submit-time validation.
