# Research: sources/graphics/vulkan-validation-layers/tests/unit/sync_val_semaphore_positive.cpp

Source group: `group-022162-165dfeb0f63a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_semaphore_positive.cpp`

**Purpose**
- Positive syncval coverage for timeline semaphore behavior across queue submits, host/device waits, stage masks, wait-before-signal ordering, and regression/memory-pressure scenarios.
- Ensures valid synchronization patterns do **not** raise hazards (including tricky ordering and cross-queue interactions).

**Important symbols/config**
- Fixture: `PositiveSyncValTimelineSemaphore : VkSyncValTest`.
- Core setup gate: `InitTimelineSemaphore()`.
- Helpers heavily used: `vkt::TimelineSignal`, `vkt::TimelineWait`, `Submit/Submit2`, `m_default_queue`, `m_second_queue`, `m_third_queue`.
- Host API paths: `semaphore.Signal()`, `semaphore.Wait()`, `GetCounterValue()`.
- Platform-guarded external semaphore tests: `#ifdef VK_USE_PLATFORM_WIN32_KHR`, `VK_KHR_EXTERNAL_SEMAPHORE_WIN32_EXTENSION_NAME`.
- Stress/manual-observation knobs: loop counts (`N=100`, `1000`, `2000`) and comments referencing `VK_SYNCVAL_SHOW_STATS`.

**Dependencies**
- `../framework/sync_val_tests.h`; optional `../framework/external_memory_sync.h`.
- Vulkan sync2 and timeline semaphore support in device/driver; some tests require multiple queues or specific queue families.

**Integration role**
- Regression suite for syncval’s timeline semaphore state model (signal resolution, pending batch traversal, cleanup of batch/signal metadata).
- Bridges queue/device synchronization semantics with syncval-internal bookkeeping correctness.

**Risks**
- Several tests rely on manual memory observation and may not detect regressions automatically.
- Busy polling (`while (semaphore.GetCounterValue() != i);`) can be CPU-heavy/flaky.
- Platform/ICD variance (MockICD skips, Win32-only branches).
- Test names/comments contain minor typos; not functional but can reduce grepability.

**Study notes**
- Track tests tied to specific bugs/issues via inline comments (e.g., wait resolution and blocked-batch traversal regressions).
- Follow-up files: syncval semaphore state internals and queue batch context cleanup logic.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_video.cpp`

**Purpose**
- Negative tests for sync hazards in Vulkan video decode/encode workflows, including DPB/reference usage and quantization map paths.
- Verifies syncval emits expected hazard classes (`WRITE-AFTER-WRITE`, `READ-AFTER-WRITE`, `WRITE-AFTER-READ`).

**Important symbols/config**
- Fixture: `NegativeSyncValVideo : VkVideoSyncLayerTest`.
- Config selection helpers: `GetConfigDecode/Encode`, `GetConfigsWithReferences`, `GetConfigsWithDpbSlots`, filter predicates.
- Session tuning: `maxDpbSlots`, `maxActiveReferencePictures`.
- Hazard assertions: `m_errorMonitor->SetDesiredError(...)`, `VerifyFound()`.
- Quantization map path uses:
  - Extension `VK_KHR_VIDEO_ENCODE_QUANTIZATION_MAP_EXTENSION_NAME`
  - Feature `videoEncodeQuantizationMap`
  - `VideoEncodeQuantizationMap`, `QuantizationMap(...)` on encode commands.

**Dependencies**
- `../framework/video_objects.h` abstractions (`VideoContext`, `VideoConfig`, barriers/resources).
- Vulkan video decode/encode capabilities; extension/feature gating and queue transfer support checks.

**Integration role**
- Confirms syncval catches missing/incorrect barriers in video pipelines, especially around output/reconstructed/reference surfaces and quantization-map image reuse.

**Risks**
- Heavy capability-dependent skipping can reduce effective coverage on limited devices.
- Correctness is tightly coupled to `VideoContext` helper semantics; helper changes can alter test meaning.
- Mixed positive/negative flow in quantization-map test requires careful monitor state handling.

**Study notes**
- Compare directly with positive counterpart to understand minimal required barriers.
- Pay attention to DPB barrier indices (`MemoryBarrier(slot,count)`) as they encode key dependency intent.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_video_positive.cpp`

**Purpose**
- Positive video sync tests that mirror negative cases and prove hazard-free operation with proper barriers and resource sequencing.
- Includes YCbCr subsampling range-generation sanity and quantization-map-safe encode flow.

**Important symbols/config**
- Fixture: `PositiveSyncValVideo : VkVideoSyncLayerTest`.
- Decode modes covered:
  - Coincide mode (`!SupportsDecodeOutputDistinct()`)
  - Distinct mode (`SupportsDecodeOutputDistinct()`).
- Barrier discipline: `context.DecodeOutput()->MemoryBarrier()`, `context.Dpb()->MemoryBarrier(...)`, `context.Bitstream().MemoryBarrier()`.
- Quantization map positive path includes explicit image layout/access transitions using `VkImageMemoryBarrier2` transfer <-> video encode stages.

**Dependencies**
- `../framework/video_objects.h`.
- Vulkan video profile support, DPB/reference capability, and quantization-map extension/feature availability.

**Integration role**
- Acts as “known-good” counterpart ensuring syncval avoids false positives under valid video synchronization and layout transitions.

**Risks**
- High skip rate on unsupported hardware paths.
- One empty conditional block in quantization-map loop (`if (QueueFamilyFlags(...) & VK_QUEUE_TRANSFER_BIT) {}`) suggests possible leftover scaffolding.
- Broad reliance on helper abstractions may mask low-level assumptions.

**Study notes**
- Use this file with `sync_val_video.cpp` as paired diff: “missing barrier” vs “required barrier.”
- Subsampling test is useful for syncval image-range internals, not just video command correctness.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_wsi.cpp`

**Purpose**
- Negative WSI/swapchain synchronization tests focusing on acquire/submit/present ordering mistakes and hazard reporting quality.
- Includes regression-oriented checks for present-after-write and acquire-wait mismatch messaging.

**Important symbols/config**
- Fixture: `NegativeSyncValWsi : VkSyncValTest`.
- Macro `REQUIRE_SUCCESS(...)` wraps VkResult checking and ensures cleanup (`m_device->Wait()`) before failing.
- Tests cover both `Submit2` and legacy `Submit` paths.
- Key hazard checks:
  - `SYNC-HAZARD-PRESENT-AFTER-WRITE`
  - `SYNC-HAZARD-WRITE-AFTER-READ`
  - message regex validation for improved diagnostics.
- One large scenario is disabled: `DISABLED_PresentAcquire`.

**Dependencies**
- `../framework/sync_val_tests.h`, swapchain/surface setup (`AddSurfaceExtension`, `InitSwapchain`).
- synchronization2 feature for specific tests.

**Integration role**
- Ensures syncval catches missing present waits and validates messaging quality for synchronization-stage guidance.
- Guards legacy/modern submit API parity in WSI hazard detection.

**Risks**
- Determinism-sensitive behavior around acquire/present timing and timeout paths.
- Disabled test reduces active coverage for an extensive scenario.
- Comments note typo (“harard”), minor but indicates low-friction maintenance debt.

**Study notes**
- `REQUIRE_SUCCESS` pattern is worth reusing when cleanup before failure is necessary.
- Compare against positive WSI file to map exact synchronization deltas that flip outcomes.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/sync_val_wsi_positive.cpp`

**Purpose**
- Positive WSI sync tests validating correct acquire/submit/present synchronization across submit APIs, multi-threading, multiple swapchains, custom-bound swapchain images, and regression scenarios.

**Important symbols/config**
- Fixture: `PositiveSyncValWsi : VkSyncValTest`.
- Broad use of:
  - `SetTargetApiVersion(...)`
  - `AddRequiredFeature(vkt::Feature::synchronization2 / timelineSemaphore)`
  - `TryTransitionToPresentLayout(...)`.
- Regression-focused tests tied to issues (`#7250`, `#8576`, `#9787`, `#10586`, `#10693`, `#11226`).
- Advanced scenarios:
  - Cross-context “resync with swapchain” variants using `QueueWaitIdle`, `DeviceWaitIdle`, and timeline host wait.
  - Secondary command buffer barrier propagation checks.
  - Fence-wait cleanup semantics for present-tracked accesses.

**Dependencies**
- `../framework/sync_val_tests.h`, `vk_format_utils.h`, `<thread>`.
- Requires robust surface/swapchain support and sometimes strict image index ordering assumptions.

**Integration role**
- Validates syncval avoids false positives in legal WSI flows, especially around internal access-context import/filter logic and concurrent operations.

**Risks**
- Many tests depend on specific acquired image order (0/1/2); can skip frequently on some platforms.
- Concurrency-heavy tests may be timing-sensitive despite mutex/fence discipline.
- Long-loop stress tests (`N=200`, `500`, `1000`) increase runtime and potential nondeterminism exposure.

**Study notes**
- The `ResyncWithSwapchain*` and `WaitForFencesClearsLastSynchronizedPresents` tests are key for understanding syncval’s internal present-access lifecycle and cleanup invariants.
- Use issue links in comments as provenance for why each edge case exists.

