# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_ray_tracing_micromap.cpp

Source group: `group-022016-15a12f013653`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_queue.cpp`

- **Purpose:** Core queue-submit validation path for `vkQueueSubmit`, `vkQueueSubmit2`/`KHR`, sparse binding, and submit-time command buffer/synchronization invariants.
- **Important symbols/configuration:** `CommandBufferSubmitState` (cross-CB state inside one submit call), `SemaphoreSubmitState`, `ValidateQueueSubmit2`, `ValidateRenderPassStripeSubmitInfo`, `ValidatePrimaryCommandBufferState`, `ValidateQueueFamilyIndices`, `ProcessSubmissionBatch`; feature gate `enabled_features.synchronization2`; many VUID selectors via `GetQueueSubmitVUID`.
- **Dependencies:** Queue/CB/semaphore/image/buffer/tensor state trackers, event/query/video-session substate hooks, QFO transfer scoreboards, `Location`/`LogError` infrastructure, Vulkan pNext parsing helpers.
- **Integration role:** Central pre-call guard before queue work is accepted; post-call recorders (`PostCallRecordQueueSubmit*`, `RecordQueueSubmit2`) propagate queued ownership-transfer bookkeeping.
- **Risks:** Highly duplicated logic between Submit and Submit2 paths (drift risk), many stateful cross-CB checks (easy regression surface), conservative early exits can hide secondary issues, and subtle ordering logic (suspend/resume, timeline monotonic checks) is easy to break.
- **Study notes:** This file is the “submit correctness hub”; when debugging queue errors, first map API path (`Submit` vs `Submit2`) then inspect CB-level checks, semaphore checks, and dynamic-rendering suspend/resume sequence.

### FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_ray_tracing.cpp`

- **Purpose:** KHR ray tracing and acceleration-structure validation: create/build/update/copy/query/device-address/shader-group APIs plus deferred-operation checks.
- **Important symbols/configuration:** `ValidateAccelerationStructureBuildGeometryInfoDevice`, `ValidateAccelerationStructureBuildScratch`, `ValidateAccelerationStructureBuildGeometryInfoUpdate`, `ValidateAccelerationStructuresDeviceScratchBufferMemoryAliasing`, `ValidateCopyAccelerationStructureInfoKHR`, `CalcTotalShaderGroupCount`, `ValidateRaytracingShaderBindingTable`, `ValidateDeferredOperation`.
- **Dependencies:** `BufferAddressValidation<>`, ray tracing utils (`rt::ComputeScratchSize`, `ComputeAccelerationStructureSize`), format/property helpers, AS/pipeline/cmd-buffer state trackers, feature flags (`accelerationStructure`, `pipelineLibraryGroupHandles`, `bufferDeviceAddressMultiDevice*`).
- **Integration role:** Main KHR RT correctness layer tying spec VUID enforcement to object-state snapshots and device-address range analysis.
- **Risks:** Large branching by geometry type + API flavor (direct/indirect/host) makes VUID routing fragile; indirect scratch validation intentionally under-approximates size (`scratch_size = 1` path); recursive shader-library traversal/group lookup is complex and easy to mis-index in deep library chains.
- **Study notes:** Best read in flows: (1) create/get-address, (2) cmd build/host build, (3) copy operations, (4) shader-group handle APIs. The repeated pattern is “resolve state -> validate memory/address/usage -> enforce update invariants.”

### FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_ray_tracing_micromap.cpp`

- **Purpose:** Minimal micromap EXT entry-point validation for deferred-operation readiness.
- **Important symbols/configuration:** `PreCallValidateCopyMicromapEXT`, `PreCallValidateCopyMicromapToMemoryEXT`, `PreCallValidateCopyMemoryToMicromapEXT`; all route to `ValidateDeferredOperation`.
- **Dependencies:** `core_validation.h` and shared deferred-operation helper from core checks.
- **Integration role:** Thin bridge ensuring micromap copy commands follow the same deferred-operation lifecycle rule used elsewhere.
- **Risks:** Very narrow coverage in this file itself; correctness depends on shared validators and other micromap checks living in different compilation units.
- **Study notes:** Treat this as a policy hook file, not the full micromap validation implementation.

### FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_ray_tracing_nv.cpp`

- **Purpose:** NV ray tracing validation set, including legacy `VK_NV_ray_tracing` acceleration structures and newer NV partitioned/cluster acceleration-structure command validation.
- **Important symbols/configuration:** `PreCallValidateCmdBuildAccelerationStructureNV`, `ValidateGeometryNV` (+ triangles/AABB helpers), `PreCallValidateCmdBuildPartitionedAccelerationStructuresNV`, `ValidateBuildPartitionedAccelerationStructureInfoNV`, `PreCallValidateCmdBuildClusterAccelerationStructureIndirectNV`, `ValidateClusterAccelerationStructureCommandsInfoNV`.
- **Dependencies:** NV state objects (`AccelerationStructureNV`), buffer-address validator utilities, device extension properties (`phys_dev_ext_props.*` for ray tracing/partitioned/cluster limits & alignments), feature gates (`partitionedAccelerationStructure`, `clusterAccelerationStructure`).
- **Integration role:** Parallel NV-specific validation track beside KHR path; enforces NV-only flags, alignments, memory visibility, and op-type specific constraints.
- **Risks:** Many address-range overlap checks and op-type/op-mode matrices are error-prone; mixed KHR/NV enum/flag usage requires careful spec-version consistency; feature/property-dependent logic can regress when extension structs evolve.
- **Study notes:** Separate mental models for three blocks: legacy NV AS build/copy, partitioned AS, cluster AS. The cluster path is especially property-driven (alignment/stride/size contracts).

