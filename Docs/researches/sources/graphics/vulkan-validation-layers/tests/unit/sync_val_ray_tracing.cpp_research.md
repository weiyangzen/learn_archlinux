# Research: sources/graphics/vulkan-validation-layers/tests/unit/sync_val_ray_tracing.cpp

Source group: `group-022160-b1f31c843452`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_positive.cpp`

**Purpose**
- Large positive/regression suite for SyncVal: verifies hazard-free synchronization patterns are accepted and that prior false positives stay fixed.
- Covers both record-time and submit-time reasoning across buffers, images, render passes, dynamic rendering, semaphores/fences, queue-family transfer, multiview, maintenance9, and extension-specific behavior.

**Important symbols/configuration**
- `class PositiveSyncVal : public VkSyncValTest` is the test fixture.
- `VkSyncValTest::InitSyncValFramework(...)` is central:
  - Enables `VK_VALIDATION_FEATURE_ENABLE_SYNCHRONIZATION_VALIDATION_EXT`.
  - Optionally disables other validation domains (`THREAD_SAFETY`, `API_PARAMETERS`, `OBJECT_LIFETIMES`, `CORE_CHECKS`) when `m_syncval_disable_core` is set.
  - Injects layer settings via `VkLayerSettingsCreateInfoEXT`:
    - `syncval_submit_time_validation`
    - `syncval_shader_accesses_heuristic`
    - `syncval_load_op_after_store_op_validation`
  - Uses test-specific defaults (`submit_time_validation=true`, `shader_accesses_heuristic=true`, `load_op_after_store_op_validation=true`).
- Convenience initializers:
  - `InitSyncVal()`, `InitTimelineSemaphore()`, `InitRayTracing()`.
- Reusable helper:
  - `GetTwoQueuesFromSameFamily(...)` for queue-pair test setup.
- Notable “meta” cases:
  - `QSBufferCopyHazardsDisabled` validates config toggle behavior.
  - Several known-limit tests (`DISABLED_*`, “passes due to LUCK”, heuristic caveats) document current model boundaries.

**Dependencies**
- Test framework and wrappers: `sync_val_tests.h`, `pipeline_helper.h`, `descriptor_helper.h`, `render_pass_helper.h`, `thread_helper.h`, `sync_settings.h`.
- Heavy use of `vkt::*` wrappers (`Buffer`, `Image`, `CommandBuffer`, `Semaphore`, `Fence`, `RenderPass`, etc.), `CreatePipelineHelper`, `CreateComputePipelineHelper`, shader snippets, and `m_errorMonitor`.

**Integration role**
- Acts as the primary “no false positives” safety net for SyncVal’s state tracking and barrier chaining logic.
- Exercises inter-feature interactions (sync2 + dynamic rendering + local read + multiview + maintenance9 + external dependencies).
- Protects regression-prone internals: subresource range expansion, descriptor offset region tracking, global barrier registry behavior, fence/semaphore transitive synchronization import, and stage/access modeling for newer commands (`Fill/UpdateBuffer`, blit, marker, resolve, resumed rendering).

**Risks / fragility**
- Platform/driver variability: many conditional skips (MockICD, optional formats/features/queues).
- Behavior depends on layer settings (especially `shader_accesses_heuristic`), so environment defaults can change observed outcomes.
- Some tests encode known inaccuracies/workarounds (atomic access handling, disabled tests), signaling unfinished model coverage.
- A few comments/assignments look typo-prone (e.g., repeated `dstAccessMask` assignments), so future refactors should preserve intent carefully.

**Study notes**
- If investigating SyncVal false positives, start with grouped themes here:
  - Barrier chaining/global barrier registry (`Chain*`, `BarrierRepeat`, `ApplyManyGlobalBarriers`)
  - Submit-time graph import (`QS*`, fence/semaphore multi-queue tests)
  - Subresource precision (`Maintenance9*`, layered/multiview tests)
  - Heuristic-sensitive shader access tests (`ExampleShaderAccessesHeuristicCausesFalsePositive`).


## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_ray_tracing.cpp`

**Purpose**
- Negative SyncVal suite focused on ray tracing and acceleration structure (AS) hazards.
- Ensures SyncVal reports correct hazard classes when AS/scratch/geometry/indirect buffers are accessed without required synchronization.

**Important symbols/configuration**
- `struct NegativeSyncValRayTracing : public VkSyncValTest`.
- Most tests call `InitRayTracing()` (from base fixture) and then stage hazards with `m_errorMonitor->SetDesiredError("SYNC-HAZARD-*")`.
- Hazard categories exercised:
  - AS build scratch/dst/source hazards
  - Geometry input buffer hazards (vertex/index/transform/AABB/instance)
  - Trace/ray-query reads racing with AS writes
  - Indirect trace argument buffer hazards
  - AS copy/serialize/deserialize source/destination hazards
  - Partial barrier mistakes for repeated AS builds (`sync AS buffer only` vs `sync scratch only`)
- Feature/extension gates:
  - `rayTracingPipelineTraceRaysIndirect`, `...Indirect2`
  - `VK_KHR_RAY_TRACING_MAINTENANCE_1_EXTENSION_NAME`
  - `VK_KHR_RAY_QUERY_EXTENSION_NAME`
  - `synchronization2` in barrier-focused cases.

**Dependencies**
- `sync_val_tests.h`, `pipeline_helper.h`, `ray_tracing_objects.h`.
- Blueprint/build helpers under `vkt::as::blueprint::*` and RT pipeline helpers (`GetTraceRaysPipeline`, `GetRayQueryComputePipeline`, `BuildBLAS`, `BuildTLAS`).

**Integration role**
- Provides targeted validation of SyncVal’s RT-specific access map and hazard classification.
- Confirms both directions of dependency update:
  - “writer then RT read” (`READ-AFTER-WRITE`)
  - “RT read/write then external write” (`WRITE-AFTER-READ` / `WRITE-AFTER-WRITE`).
- Serves as regression coverage for newer RT commands and serialization pathways.

**Risks / fragility**
- Strongly dependent on RT feature availability and ICD behavior; multiple MockICD skips.
- Exact string matching on hazard IDs can be brittle if diagnostics are renamed/refined.
- Primarily negative coverage; complementary positive RT sync patterns may be elsewhere and are needed for full confidence.

**Study notes**
- For RT SyncVal debugging, map each command to expected stage/access footprints first (AS build, trace, ray query, copy/serialize), then compare with these tests’ expected hazard direction.
- The two “build-after-build with incomplete barrier scope” tests are useful minimal repros for distinguishing scratch-buffer vs AS-buffer synchronization responsibilities.

