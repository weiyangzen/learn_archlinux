# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_sync_vuid_maps.cpp

Source group: `group-022019-bd2370d2bb1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_state_tracker.cpp`

- **Purpose**: Implements `core::CommandBufferSubState` and `core::QueueSubState` behavior used by CoreChecks to track per-command-buffer/queue state, record side effects of commands, and defer some validation to execute/submit/retire time.
- **Important symbols/configuration**: `ResetCBState`, `Record*` family (copy/image/barrier/event/query/video/renderpass), `Submit`, `Retire`, `RecordExecuteCommand`; state buckets like `custom_resolve`, viewport/scissor masks (`mask`, `count_mask`, `trashed_mask`), `qfo_transfer_*_barriers`, `event_signaling_states`, `wait_event*_submit_infos`, `query_updates`, `queue_submit_functions`.
- **Dependencies**: Strongly coupled to `CoreChecks`, `vvl::CommandBuffer`, `vvl::Queue`, `vvl::*` state objects (buffer/image/query/pipeline/renderpass/video/event), and utility helpers (`Location`, `FindStructInPNextChain`, `LogError`, `TrackImageFirstLayout`, barrier/query helpers).
- **Integration role**: This is the “record-time state machine” behind CoreChecks. It accumulates command effects, merges secondary CB effects into primary CBs, executes deferred callbacks at submit, and finalizes query/event state at retire.
- **Risks**: Heavy deferred-lambda model increases lifetime/ordering complexity; easy to introduce stale captures or lock-order bugs. Bitmask math (`1u << count`) assumes bounded counts. Multiple sync1/sync2 and dynamic-rendering branches create regression surface when spec behavior changes.
- **Study notes**: Best reading path is lifecycle order: `Created` → `Begin`/`Record*` → `RecordExecuteCommand` → `Submit` → `Retire`. Cross-check with `CoreChecks::Validate*` callsites to understand what is validated immediately vs deferred.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_state_tracker.h`

- **Purpose**: Declares CoreChecks-specific substate classes and their override surface for command/queue tracking.
- **Important symbols/configuration**: `CommandBufferSubState` public override API (record hooks for render, sync, query, video, copy, etc.); internal state structs `CustomResolve`, `Viewport`, `Scissor`; callback vectors (`queue_submit_functions`, `event_updates`, `cmd_execute_commands_functions`, `query_updates`); enums/types consumed from sync and state-tracker layers.
- **Dependencies**: Inherits from `vvl::CommandBufferSubState` and `vvl::QueueSubState`; references `CoreChecks`, `SubmitTimeTracker`, `EventMap`, shader/pipeline/query/video state types.
- **Integration role**: Defines the contract used by the generic command buffer state tracker to invoke CoreChecks-specific recording and submit/retire logic.
- **Risks**: Very broad interface; adding new Vulkan commands/extensions requires touching this API and cpp implementation consistently. Callback vector signatures are complex and easy to misuse.
- **Study notes**: Use this header as an index of all command categories CoreChecks tracks; then map each override to cpp implementation.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_sync_vuid_maps.cpp`

- **Purpose**: Centralized lookup tables and selectors from validation context (`Location`, enum error types, stage/access/layout bits) to exact Vulkan VUID strings.
- **Important symbols/configuration**: `GetFeatureNameMap`, `GetBadFeatureVUID`, `GetBadAccessFlagsVUID`, `GetStageQueueCapVUID`, `GetBarrierQueueVUID`, `GetBadImageLayoutVUID`, `GetBufferBarrierVUID`, `GetImageBarrierVUID`, `GetQueueSubmitVUID`, `GetDynamicRenderingBarrierVUID`; large static maps keyed by `Key`, stage/access flags, and error enums.
- **Dependencies**: `error_location.h` (`Key`, `FindVUID`, `Func/Struct/Field`), enums from `cc_sync_vuid_maps.h`, Vulkan flag/layout enums.
- **Integration role**: Keeps VUID policy data out of procedural validation code; CoreChecks asks these helpers for the precise VUID when logging errors.
- **Risks**: High drift risk with Vulkan spec evolution (new flags, changed VUIDs). Missing map entries fall back to `UNASSIGNED-*` (assert helps in debug only). Large duplicated tables are error-prone (including naming typos like `GetStageMaskErrorsAccelerationStructurCopy`).
- **Study notes**: Treat as data layer; focus on map shape and selector precedence (exact function+field vs struct+field fallback), not algorithmic complexity.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_sync_vuid_maps.h`

- **Purpose**: Public declarations for VUID lookup helpers and error enums used by CoreChecks sync/barrier/submit validation paths.
- **Important symbols/configuration**: Error enums (`QueueError`, `BufferError`, `ImageError`, `SubmitError`, `DynamicRenderingBarrierError`), lookup function declarations, and `GetImageBarrierVUIDFunctor`.
- **Dependencies**: Forward-declared `Location`, `DeviceExtensions`; uses Vulkan core types and custom unordered map container.
- **Integration role**: Stable interface boundary between validation logic and the VUID mapping data implementation in `cc_sync_vuid_maps.cpp`.
- **Risks**: Header/implementation enum mismatch risk when adding new error categories; duplicate forward declaration of `DeviceExtensions` indicates minor hygiene debt.
- **Study notes**: Start from enums here to understand the error taxonomy, then inspect corresponding map in cpp for concrete VUID coverage.

