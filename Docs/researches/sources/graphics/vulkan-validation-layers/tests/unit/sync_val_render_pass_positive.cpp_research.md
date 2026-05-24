# Research: sources/graphics/vulkan-validation-layers/tests/unit/sync_val_render_pass_positive.cpp

Source group: `group-022161-56bf138be8e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_ray_tracing_positive.cpp`

- **Purpose:** Positive SyncVal coverage for ray tracing and acceleration-structure workflows; verifies legal synchronization patterns are accepted (no false positives).
- **Important symbols/config:**
  - `PositiveSyncValRayTracing : VkSyncValTest`
  - Helper methods on `VkSyncValTest`: `GetSerializationDeserializationBuffer`, `GetRayQueryComputePipeline`, `GetTraceRaysPipeline`, `BuildBLAS`, `BuildTLAS`
  - Frequent feature/extension gates: `synchronization2`, `rayQuery`, `rayTracingMaintenance1`, indirect trace features, API 1.3.
- **Dependencies:** `sync_val_tests.h`, `pipeline_helper.h`, `ray_tracing_objects.h`; Vulkan RT commands (`CmdBuildAccelerationStructuresKHR`, `CmdTraceRays*KHR`, AS copy/serialize/deserialize commands).
- **Integration role:** Acts as a “known-good” counterpart to negative RT sync tests, especially around AS build/copy/read/write hazards, stage/access equivalence, and barrier correctness.
- **Risks/edge cases:**
  - High sensitivity to feature availability and driver behavior (`IsPlatformMockICD` skips serialization query path).
  - Tests rely on subtle stage/access semantics (e.g., `BUILD` vs `COPY` stage equivalence), so spec/tooling changes can flip expectations.
  - Some tests intentionally use unusual valid patterns (in-place update, partial buffer writes) that can regress in tracking logic.
- **Study notes:** Good reference for legal AS sync recipes: build→trace barriers, copy stage protection, serialization buffer dependencies, and update-mode source/destination handling.

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_render_pass.cpp`

- **Purpose:** Negative SyncVal tests for render-pass hazards; ensures violations are detected and reported with expected hazard classes.
- **Important symbols/config:**
  - `NegativeSyncValRenderPass : VkSyncValTest`
  - Heavy use of `RenderPassSingleSubpass`, manual `VkRenderPassCreateInfo`, `VkSubpassDependency`.
  - Expected errors include `SYNC-HAZARD-WRITE-AFTER-WRITE`, `READ-AFTER-WRITE`, `WRITE-AFTER-READ`, `WRITE-RACING-WRITE`.
  - Frequent gating by `VK_KHR_load_store_op_none`, API 1.4, `multiview`.
- **Dependencies:** `sync_val_tests.h`, `render_pass_helper.h`; attachment load/store ops, resolve behavior, subpass transitions, multiview masks.
- **Integration role:** Stresses sync validator decisions inside render-pass implicit operations (load/store/layout transitions/resolve/clear) and multiview view-selection semantics.
- **Risks/edge cases:**
  - Relies on implementation-defined attachment access granularity assumptions (clear may touch full attachment).
  - Multiview tests are easy to misread; layer selection comes from view mask, not clear rect layer fields.
  - Hazard expectations depend on subtle subpass dependency masks and implicit external deps.
- **Study notes:** Strong corpus for “why this is hazardous even when regions look disjoint,” especially with load/store op NONE, resolve ordering, and multiview broadcast behavior.

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_render_pass_positive.cpp`

- **Purpose:** Positive render-pass synchronization tests; verifies correct barriers/dependencies and safe multiview patterns do not trigger false hazards.
- **Important symbols/config:**
  - `PositiveSyncValRenderPass : VkSyncValTest`
  - Mirrors many negative scenarios with corrected sync (`VkImageMemoryBarrier2`, proper `VkSubpassDependency`, external deps per subpass).
  - Covers API 1.1/1.3/1.4 combinations; `synchronization2`, `multiview`.
- **Dependencies:** Same render-pass framework and pipeline helpers; uses input attachments, resolve, load/store semantics, depth/stencil behavior.
- **Integration role:** Baseline for accepted render-pass synchronization and multiview scoping rules; protects against over-reporting in SyncVal.
- **Risks/edge cases:**
  - Positive/negative pair drift can hide regressions if one side updates without the other.
  - Multiview subpass selection logic (first loadOp / last storeOp per view) is nontrivial and fragile to engine changes.
- **Study notes:** Best companion file to the negative render-pass suite; compare test pairs to infer minimum sync needed for each hazard class.

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_reporting.cpp`

- **Purpose:** Negative tests focused on SyncVal error-report quality, not just hazard detection.
- **Important symbols/config:**
  - `NegativeSyncValReporting : VkSyncValTest`
  - Validates debug-label path reporting (`VK_EXT_debug_utils`) across primary/secondary CBs and queue submits.
  - Regex-based checks for resource-name attribution (`SetDesiredErrorRegex`) and compact stage/access formatting.
  - Includes regression coverage for stale label handling and message content correctness.
- **Dependencies:** `sync_val_tests.h`; debug utils labels, queue submission paths, descriptor-based compute accesses, synchronization2 meta-stage/access reporting.
- **Integration role:** Guards diagnosability: correct prior-access region chain, correct resource identity in messages, and stable textual formatting of stage/access info.
- **Risks/edge cases:**
  - Message-format assertions can be brittle if wording/normalization changes.
  - Queue/secondary-CB label composition is complex and prone to regressions.
  - Tests intentionally run near invalid-state boundaries (e.g., stale label command scenario) to catch crash-prone code paths.
- **Study notes:** Key file for understanding SyncVal UX guarantees: “what hazard happened” plus “where previous access came from” plus “which resource is implicated.”

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_semaphore.cpp`

- **Purpose:** Negative timeline-semaphore synchronization tests targeting wait/signal ordering and scope mismatches across queues.
- **Important symbols/config:**
  - `NegativeSyncValTimelineSemaphore : VkSyncValTest`
  - Uses `InitTimelineSemaphore`, `Submit2`, `vkt::TimelineWait`, `vkt::TimelineSignal`, host-side `semaphore.Signal`.
  - Exercises initial value waits, wait-before-signal, stage mask mismatch, and multi-queue race scenarios.
- **Dependencies:** `sync_val_tests.h`; Vulkan timeline semaphore submit2 model, multiple queue support (`m_second_queue`, `m_third_queue`).
- **Integration role:** Validates SyncVal’s cross-submit and cross-queue dependency graph for timeline semaphores, including non-intuitive wait-before-signal flows.
- **Risks/edge cases:**
  - Some tests note known classification limitations (`TODO` expects racing-write but gets WAW).
  - Queue-thread unblocking “cleanup signals” indicate tests can leave blocked work if a validation error aborts record path.
  - Requires multi-queue hardware paths for broader coverage; otherwise skipped.
- **Study notes:** Useful for learning practical timeline-semaphore pitfalls: waiting on value `0`, stage-scope mismatches, and the difference between ordering and actual memory visibility.

