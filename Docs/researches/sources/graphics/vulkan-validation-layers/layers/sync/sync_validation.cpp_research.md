# Research: sources/graphics/vulkan-validation-layers/layers/sync/sync_validation.cpp

Source group: `group-022063-27af3dab07e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_submit.cpp`
**Purpose**
- Implements submit-time synchronization state transitions for SyncVal: semaphore signal/wait resolution, queue batch context merging, present/acquire handling, and per-batch access-log lifecycle.

**Important symbols / configuration**
- `SignalInfo`, `SignalsUpdate`: central data path for binary/timeline signal registration and wait resolution.
- `QueueBatchContext`: per-submit (or acquire pseudo-submit) execution/access container; owns `AccessContext`, `SyncEventsContext`, `BatchAccessLog`, tag ranges, and queue sync tags.
- `PresentedImage`, `AcquiredImage`, `LastSynchronizedPresent`: swapchain/present-acquire synchronization model.
- Predicates used for host/device waits: `WaitQueueTagPredicate`, `DeviceWaitPredicate`, `WaitAcquirePredicate`.
- `BatchAccessLog::Trim`: memory-control logic retaining only tag-referenced log slices.

**Dependencies**
- Sync core types from `sync_validation.h`, `sync_image.h`, `sync_reporting.h`, plus state-tracker objects (`vvl::Semaphore`, `vvl::Swapchain`, `vvl::Image`, `vvl::Queue`).
- Uses Vulkan stage/access enums and SyncVal-specific pseudo-stage/access for present engine.

**Integration role**
- Called by higher-level `SyncValidator` submit/present/acquire flows to:
  - resolve waits into concrete source batches,
  - import/merge access state with semaphore semantics,
  - perform hazard validation for present,
  - record usage logs for later hazard reporting,
  - maintain queue-to-queue sync frontier (`queue_sync_tag_`).

**Risks / edge cases**
- Correctness heavily depends on strict tag monotonicity and queue ID bookkeeping.
- Timeline wait resolution intentionally picks one qualifying signal; multi-queue matching signals can still leave app-side race potential.
- External timeline wait-before-signal is treated as satisfied (cannot track signal source), potentially missing hazards.
- Present/acquire special handling is subtle; wrong tag comparisons could over/under-synchronize present-engine accesses.
- Memory/perf pressure if retained signal/batch/log references are not trimmed as intended.

**Study notes**
- Trace this path first: `ResolveSubmitWaits` -> `ResolveSubmitSemaphoreWait` -> `ValidateSubmit` -> `RegisterSignals`.
- Then study present path: `ResolvePresentWaits` -> `DoQueuePresentValidate` -> `DoPresentOperations` + swapchain export.
- For debugging hazard provenance, inspect `BatchAccessLog::GetAccessRecord` and tag-range math.

---

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_submit.h`
**Purpose**
- Declares the submit/present synchronization model and data structures used by SyncVal runtime.

**Important symbols / configuration**
- Core structs: `SignalInfo`, `SignalsUpdate`, `RemoveTimelineSignalsRequest`, `FenceHostSyncPoint`, `TimelineHostSyncPoint`.
- Swapchain records: `PresentedImageRecord`, `PresentedImage`, `AcquiredImage`, `LastSynchronizedPresent`.
- Queue orchestration: `QueueState`, `UnresolvedBatch`, `QueueBatchContext`.
- Logging/provenance: `BatchAccessLog` (`BatchRecord`, `AccessRecord`, `CBSubmitLog`).

**Dependencies**
- `sync_command_buffer.h`, queue state tracking, `small_vector`, `range_map`, plus Vulkan semaphore/queue/swapchain/image primitives.

**Integration role**
- Defines interfaces consumed by `sync_validation.cpp` queue submit/present processing and by other sync modules that need batch/access provenance.

**Risks / design constraints**
- `QueueBatchContext` is central and stateful; misuse can desync tags, event context, and access context.
- `AcquiredImage` stored via `shared_ptr` in `SignalInfo` for memory tradeoff; lifetime/allocation behavior matters under heavy acquire traffic.
- `UnresolvedBatch` ordering constraint is critical: head unresolved wait gates all following batches on that queue.

**Study notes**
- Read class comments in order: `UnresolvedBatch` -> `LastSynchronizedPresent` -> `QueueState` -> `QueueBatchContext`.
- Keep a mental model of “recorded command-buffer accesses” vs “resolved queue-batch accesses”.

---

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_validation.cpp`
**Purpose**
- Main SyncVal implementation for Vulkan command validation/recording and queue submit-time synchronization propagation.

**Important symbols / configuration**
- Runtime toggles:
  - `syncval_settings.submit_time_validation`
  - env vars `VK_SYNCVAL_SHOW_STATS`, `VK_SYNCVAL_DEBUG_COMMAND_NUMBER`, `VK_SYNCVAL_DEBUG_RESET_COUNT`, `VK_SYNCVAL_DEBUG_CMDBUF_PATTERN`
- Queue/submit orchestration:
  - `ProcessQueueSubmit`, `PropagateTimelineSignals`, `ApplySignalsUpdate`, `ProcessQueuePresent`, `RecordAcquireNextImageState`.
- Host synchronization application:
  - `WaitForFence`, `WaitForSemaphore`, `ApplyTaggedWait`, `ApplyAcquireWait`, idle handlers.
- Large set of `PreCallValidate*` / `PostCallRecord*` handlers for hazard detection and access-state recording across copy/draw/dispatch/video/RT/AS ops.

**Dependencies**
- Sync subsystems (`sync_error_messages`, `sync_image`, sync ops classes), state tracker (`Buffer`, `Image`, `Queue`, `Semaphore`, `Fence`, `AccelerationStructure`, video state), utility helpers and Vulkan structs.

**Integration role**
- Bridges API interception to SyncVal internals:
  - validate hazards before command execution,
  - record access footprints with tags,
  - maintain cross-queue synchronization graph via semaphore/fence/timeline events,
  - preserve enough provenance for precise error reporting.

**Risks / edge cases**
- Submit-time logic is lock-sensitive (`queue_mutex_`) and order-sensitive; mistakes can corrupt global sync state.
- Timeline signal retention is bounded; pruning avoids memory growth but can reduce diagnostic completeness.
- Host wait semantics intentionally conservative (`wait_all` handling); some partial waits cannot safely be modeled.
- Device-address-based buffer lookup (`GetSingleBufferFromDeviceAddress`) declines aliasing cases, so alias-heavy apps may get reduced sync coverage.
- Some TODO-marked paths indicate incomplete test coverage or optional future validation depth.

**Study notes**
- Best reading order:
  1. Constructor/setup + queue initialization (`FinishDeviceSetup`).
  2. Submit/present/acquire pipeline (`ProcessQueueSubmit`, `PropagateTimelineSignals`, `ProcessQueuePresent`, `RecordAcquireNextImageState`).
  3. Host sync and idle behavior.
  4. Representative validate/record pairs (copy, barrier, draw indirect, AS build, video).
- Treat validate/record pairs as a repeated pattern: `DetectHazard(...)` then `UpdateAccessState(...)` with matching usage tags.

