# Research: sources/graphics/vulkan-validation-layers/layers/sync/sync_hazard_detection.cpp

Source group: `group-022061-9ea863e4b828`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_command_buffer.cpp`
- **Purpose:** Core syncval command-buffer execution model for hazard validation (`Validate*`) and state mutation (`Record*`) across draw/dispatch, render pass/dynamic rendering, transfer ops, clear ops, video encode/decode, and secondary-CB execution.
- **Important symbols/configuration:** `CommandExecutionContext`, `CommandBufferAccessContext`, `CommandBufferSubState`; command tagging via `NextCommandTag`/`NextSubCommandTag`; handle attachment via `AddCommandHandle*`; `syncval_settings.shader_accesses_heuristic`; maintenance7 `separateDepthStencilAttachmentAccess`; debug checkpoint env vars (`VK_SYNCVAL_DEBUG_*`).
- **Dependencies:** `AccessContext`, `SyncEventsContext`, `RenderPassAccessContext`, `SyncOpBase` hierarchy, `ErrorMessages`, state tracker types (`Buffer`, `Image`, `ImageView`, `DescriptorSet`, `Pipeline`, `VideoSession`, `RenderPass`), SPIR-V resource interface metadata.
- **Integration role:** Bridges Vulkan command recording with syncval’s resource timeline: detects hazards before use, records accesses with precise range/subresource tags, replays sync ops for executed secondary CBs, and exports rich usage logs for submit-time diagnostics.
- **Risks/limitations:** Large duplicated Validate/Record paths (explicit TODO says bug-prone); descriptor arrays intentionally skipped (false-positive avoidance at cost of blind spots); several TODO gaps (instance-rate vertex range, index-driven vertex range, inline uniform blocks, submit-time render-pass-instance offsetting); asserts on unexpected shader stages can hard-fail debug builds.
- **Study notes:** Focus on tag/handle plumbing first (`ResourceUsageRecord`, `ResourceUsageTagEx`), then dynamic rendering begin/end flows, then descriptor hazard heuristic logic. The render-pass/dynamic-rendering dual path is key to understanding attachment ordering correctness.

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_command_buffer.h`
- **Purpose:** Public/internal interface and data-model declarations for command-buffer sync tracking.
- **Important symbols/configuration:** `ResourceUsageRecord`, `ResourceUsageInfo`, `HandleRecord`, `SubCommandType`, `AlternateResourceUsage`, `CommandExecutionContext`, `CommandBufferAccessContext`, `CommandBufferSubState`.
- **Dependencies:** `sync_render_pass.h`, `sync_reporting.h`, command buffer state tracker, sync op framework, access context/event context.
- **Integration role:** Defines the canonical log/metadata schema consumed by hazard reports and submit-time reconciliation; establishes API contracts used by command recording hooks.
- **Risks/limitations:** Structure-size sensitivity noted in comments; manual lifetime rules (`SetSelfReference`, `Destroy`) are correctness-critical; TODOs indicate semantic debt (e.g., command index meaning, render pass instance uniqueness across submits).
- **Study notes:** Treat this as the contract file; pair each declaration with its `.cpp` implementation to understand invariants (especially command tags, subcommands, handle ranges, proxy-context behavior).

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_common.cpp`
- **Purpose:** Small shared utility implementations for access-range construction.
- **Important symbols/configuration:** `kFullRange`, `MakeRange(start,size)`, `MakeRange(buffer,offset,size)` (with `VK_WHOLE_SIZE` and buffer-bound clamping).
- **Dependencies:** `vvl::Buffer` state.
- **Integration role:** Canonical range normalization used by many hazard update/detect paths.
- **Risks/limitations:** Arithmetic/clamping semantics are centralized here; mistakes propagate broadly. Behavior when `offset >= size` intentionally returns empty range.
- **Study notes:** Verify all callers assume half-open range `[begin,end)` and can handle empty ranges.

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_common.h`
- **Purpose:** Common syncval types/constants and utility templates.
- **Important symbols/configuration:** `QueueId`, `ResourceUsageTag`, `ResourceUsageTagEx`, `AccessRange`, `kInvalidTag`, `kDepthStencilAspects`, `GetAccessInfo`; templates `CachedInsertSet` and `ThreadSafeLookupTable`.
- **Dependencies:** generated sync access metadata (`sync_validation_types.h`), range/limits containers, subresource adapter.
- **Integration role:** Shared primitive layer used across command tracking, hazard detection, and reporting.
- **Risks/limitations:** `ThreadSafeLookupTable` uses snapshot copy-on-write (great read path, potentially expensive insert path/memory churn); `CachedInsertSet` cache is direct-mapped and intentionally lossy.
- **Study notes:** Understand these templates to reason about performance tradeoffs in syncval hot paths vs initialization/registration paths.

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_error_messages.cpp`
- **Purpose:** Centralized formatting of sync hazard diagnostics with optional structured properties.
- **Important symbols/configuration:** `ErrorMessages::Error` base path; specialized builders (`BufferError`, descriptor errors, render-pass/dynamic-rendering errors, barrier/present/video/first-use); `AdditionalMessageInfo`; `syncval_settings.message_extra_properties`.
- **Dependencies:** `SyncValidator` formatting/logging, hazard result types, descriptor/pipeline/renderpass state types, reporting property helpers.
- **Integration role:** Converts raw hazard detection outcomes into actionable, context-rich messages (resource ranges, descriptor coordinates, attachment ops, layouts, region indices).
- **Risks/limitations:** Message quality depends on upstream tagging/resource-handle attribution; some text depends on current context assumptions (e.g., render pass context availability in specific error builders).
- **Study notes:** Good entry point for understanding what syncval considers “explainable context”; compare message properties with machine-consumable reporting needs.

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_error_messages.h`
- **Purpose:** Interface declaration for sync hazard message generation API.
- **Important symbols/configuration:** `ErrorMessages` methods grouped by resource/op category; constructor binds `SyncValidator&`.
- **Dependencies:** sync common/reporting headers, Vulkan types, forward declarations of hazard/context/state classes.
- **Integration role:** Stable callable surface used throughout validation paths to keep error formatting decoupled from hazard detection logic.
- **Risks/limitations:** Broad API surface can drift without strict consistency tests; typo-level API details (e.g., parameter naming inconsistencies) hint maintainability overhead.
- **Study notes:** Use as an index of all syncval error classes; map each method to emit sites in command/renderpass/barrier validation code.

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_hazard_detection.cpp`
- **Purpose:** Core hazard-detection engine over `AccessContext` maps for direct, attachment, barrier, event-scope, first-use, async, and marker hazards.
- **Important symbols/configuration:** `ForEachEntryInRangesUntil`, `DoDetect`, detector classes (`HazardDetector`, `HazardDetectorAttachment`, `HazardDetectFirstUse`, `BarrierHazardDetector`, `EventBarrierHazardDetector`, `HazardDetectorMarker`), `DetectOptions` (`kDetectAll`, async/previous paths), `load_op_after_store_op_validation`.
- **Dependencies:** `AccessContext`/`AccessState`, image range generation (`ImageRangeGen`), ordering rules, sync barrier metadata, subpass dependency resolution.
- **Integration role:** Algorithmic heart of syncval: all higher-level Validate* paths eventually reduce to these map/range intersection checks and hazard predicates.
- **Risks/limitations:** Complex iterator/range logic is correctness-sensitive; previous-subpass recursive descent and async scans may be costly in worst-case maps; behavior heavily depends on accurate range generation and finalized-first-access indexing.
- **Study notes:** Start with `DetectHazardRange` and `DetectHazardOneRange`, then async path, then first-use optimization path (`sorted_first_accesses_` vs full-map fallback).

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_image.cpp`
- **Purpose:** Sync-specific image substate and image-range generation, including opaque address handling for tiled/swapchain/aliased images.
- **Important symbols/configuration:** `ImageSubState`, `SetOpaqueBaseAddress`, `GetResourceBaseAddress`, `MakeImageRangeGen` overloads, free `MakeImageRangeGen(view...)`.
- **Dependencies:** image/swapchain state tracker, fake-memory allocator via device state, subresource adapter encoder.
- **Integration role:** Supplies canonical image address/range mapping consumed by hazard detection and access-state updates.
- **Risks/limitations:** Non-simple binding returns empty generators (hazard tracking intentionally bypassed for unsupported binding complexity); alias/opaque base logic assumes compatible internal representation sizing; there is a suspicious `if (view.Invalid()) ImageRangeGen();` statement with no `return` in one overload.
- **Study notes:** Essential for understanding how syncval projects image subresources into linearized address intervals and preserves alias coherence.

## `sources/graphics/vulkan-validation-layers/layers/sync/sync_image.h`
- **Purpose:** Declarations for sync image/swapchain substates and image range helpers.
- **Important symbols/configuration:** `ImageSubState` API, `SubState` accessors, `MakeImageRangeGen` overloads, `SwapchainSubState` present tracking helpers.
- **Dependencies:** `sync_submit.h`, image/wsi state tracker types.
- **Integration role:** Type bridge between core state tracker objects and syncval-specific image/present lifecycle tracking.
- **Risks/limitations:** Correctness depends on every relevant `vvl::Image`/`vvl::Swapchain` using the sync substate hooks consistently.
- **Study notes:** Pair with `sync_submit` and present-path code to follow image ownership/hazard flow through acquire-present cycles.

