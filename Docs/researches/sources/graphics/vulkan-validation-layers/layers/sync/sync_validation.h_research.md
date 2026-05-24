# Research: sources/graphics/vulkan-validation-layers/layers/sync/sync_validation.h

Source group: `group-022064-48a5fc4c13d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/layers/sync/sync_validation.h`

**Purpose**
- Declares the sync-validation layer’s core device object (`syncval::SyncValidator`) and instance proxy (`syncval::Instance`).
- Defines the public validation/recording hook surface for Vulkan API calls that affect synchronization hazards, resource access tracking, queue submit/present flow, and host/device sync.
- Acts as the central interface between Vulkan call interception and internal sync state models (`AccessContext`, `BatchContext`, signal/fence tracking).

**Important symbols / configuration**
- `class Instance : vvl::InstanceProxy`: minimal instance-level proxy (comment notes sync validation has no instance-level functionality).
- `class SyncValidator : vvl::DeviceProxy`: primary class with extensive `PreCallValidate*` and `PostCallRecord*` overrides.
- `mutable Stats stats` and `const bool report_stats_ = false`: instrumentation; constructor/destructor ordering requirement is explicitly documented.
- `mutable std::atomic<ResourceUsageTag> tag_limit_{1}` + `ReserveGlobalTagRange(...)`: global tag allocator for resource usage logs (0 intentionally invalid).
- Queue/signal state:
  - `std::vector<QueueState> queue_states_`, `QueueId queue_id_limit_`, `std::mutex queue_mutex_`
  - `binary_signals_`, `timeline_signals_`
  - `waitable_fences_`, `host_waitable_semaphores_`
- Timeline pressure control:
  - `EnsureTimelineSignalsLimit(...)` documents signal-pruning policy and correctness rationale.
- Debug knobs:
  - `debug_command_number`, `debug_reset_count`, `debug_cmdbuf_pattern`.

**Dependencies**
- Vulkan C API: `<vulkan/vulkan.h>` and many Vulkan structs in method signatures.
- Validation framework base classes/types from `state_tracker/state_tracker.h` (`vvl::DeviceProxy`, `vvl::InstanceProxy`, `RecordObject`, `ErrorObject`, etc.).
- Sync subsystem headers:
  - `sync_common.h`, `sync_access_context.h`, `sync_command_buffer.h`, `sync_submit.h`, `sync_error_messages.h`, `sync_stats.h`
- Utility/container support: `containers/limits.h`, `vvl::unordered_map`, STL atomics/mutex/deque/vector/function.

**Integration role**
- This is the main contract for sync validation inside Vulkan-ValidationLayers: command/queue/present/semaphore/fence/event operations funnel through these overrides.
- Couples API interception to internal hazard analysis by pairing:
  - validate phase (`PreCallValidate*`) for hazard detection and error emission (`SyncError`),
  - record phase (`PostCallRecord*`/`PreCallRecord*`) for state evolution.
- Covers broad feature domains: render passes, dynamic rendering, barriers/events, transfer ops, indirect/count buffers, video commands, ray tracing, acceleration structures, present/acquire, and timeline semaphores.

**Risks / complexity hotspots**
- Very high surface area in one class; regression risk when adding/altering Vulkan entrypoints.
- Concurrency-sensitive shared state (`tag_limit_`, queue/signal maps, host wait tracking) requires strict locking/atomic discipline.
- Dual API paths (`KHR` vs core, legacy vs sync2) can drift semantically if implementations diverge.
- Header only shows declarations; behavioral guarantees depend on `.cpp` definitions and invariant enforcement there.
- Signal-pruning logic (`EnsureTimelineSignalsLimit`) is subtle; incorrect assumptions can hide sync history needed for diagnostics.

**Study notes**
- Start from lifecycle and submit/present methods: `ProcessQueueSubmit`, `ProcessQueuePresent`, `ApplySignalsUpdate`, `PropagateTimelineSignals`.
- Then map a few representative command flows end-to-end (e.g., `CmdPipelineBarrier2`, `CmdDrawIndirectCount`, `CmdTraceRaysKHR`) across validate/record pairs.
- Track where `ResourceUsageTag` ranges are reserved/consumed to understand hazard provenance.
- Compare handling of equivalent commands across core/KHR/AMD variants to spot shared helpers vs duplicated logic.

