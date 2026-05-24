# Research: sources/graphics/vulkan-validation-layers/layers/best_practices/bp_synchronization.cpp

Source group: `group-022004-7771c587273a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/best_practices/bp_ray_tracing.cpp`
- **Purpose:** Adds best-practice validation for ray tracing acceleration-structure build/bind paths (NV and KHR entry points).
- **Important symbols/configuration:** `ValidateBuildAccelerationStructure`, `PreCallValidateCmdBuildAccelerationStructure*`, `PreCallValidateBindAccelerationStructureMemoryNV`, vendor gate `kBPVendorNVIDIA`, warning IDs like `BestPractices-NVIDIA-AccelerationStructure-NotAsync`.
- **Dependencies:** `BestPractices` logging helpers, `vvl::CommandBuffer` state (`GetQueueFlags()`), `vvl::AccelerationStructureNV` substate (`memory_requirements_checked`).
- **Integration role:** Front-door pre-call hooks normalize multiple Vulkan commands into shared heuristics; tied to state-tracker bookkeeping that marks memory requirements queries.
- **Risks:** Queue-choice warning is heuristic (not correctness); memory-requirements warning relies on tracked call history and may trigger in uncommon flows.
- **Study notes:** Compare with state updates for AS memory requirements to confirm `memory_requirements_checked` is always set on all query variants.

## FILE: `sources/graphics/vulkan-validation-layers/layers/best_practices/bp_render_pass.cpp`
- **Purpose:** Validates render pass and dynamic rendering usage for performance/intent issues across vendors (Arm/IMG/NVIDIA).
- **Important symbols/configuration:** `RenderPassUsesAttachmentAsResolve`, `ValidateCmdBeginRenderPass`, `ValidateCmdBeginRendering`, `ValidateCmdEndRenderPass`, extension gate `vk_ext_multisampled_render_to_single_sampled`, vendor gates (`kBPVendorArm`, `kBPVendorIMG`, `kBPVendorNVIDIA`), warning IDs for loadOp/clear/resolve/depth-prepass/redundant attachments.
- **Dependencies:** Format helpers (`vkuFormat*`), render pass state (`vvl::RenderPass`), command buffer BP substate (`bp_state::SubState`), physical-device format query dispatch, NVIDIA clear-color/Z-cull validators.
- **Integration role:** Central runtime heuristics at begin/end render scopes; consumes attachment-touch data recorded in `bp_state::CommandBufferSubState`.
- **Risks:** Heuristics can be architecture-sensitive and noisy; clear-value indexing assumes render-pass attachment ordering; some checks depend on accurate attachment-touch tracking.
- **Study notes:** Cross-check `RenderPassUsesAttachmentOnTile` and attachment-touch recording logic to understand false-positive boundaries.

## FILE: `sources/graphics/vulkan-validation-layers/layers/best_practices/bp_state.cpp`
- **Purpose:** Implements best-practices substate machines for images and command buffers, including render-pass attachment tracking, queue-submit deferred checks, and NVIDIA-specific Z-cull/tess-geometry-mesh tracking.
- **Important symbols/configuration:** `ImageSubState` usage grid, `CommandBufferSubState` record hooks, `queue_submit_functions` / `queue_submit_functions_after_render_pass`, `event_signaling_state`, `RenderPassState`, NVIDIA methods (`RecordBindZcullScopeNV`, `RecordCmdDrawTypeNVIDIA`), `GetAttachmentAccess`.
- **Dependencies:** Core state tracker objects (`vvl::Image`, `vvl::CommandBuffer`, `vvl::Pipeline`, `vvl::RenderPass`, `vvl::Queue`), utility `ForEachSubresource`, format helpers, validator callbacks (`QueueValidateImage*`, `RecordClearColor`, `PipelineUsedInFrame`).
- **Integration role:** This is the recording-side backbone feeding later pre-call validation warnings; it captures per-command intent and defers queue-time checks.
- **Risks:** High coupling to Vulkan command ordering and active render pass/framebuffer assumptions; secondary-command merge behavior is subtle; NVIDIA scope/state transitions are easy to desync if future hooks miss resets.
- **Study notes:** Trace lifecycle edges (`Begin*`, `NextSubpass`, `End*`, `ExecuteCommands`, `Reset`) when debugging unexpected BP warnings.

## FILE: `sources/graphics/vulkan-validation-layers/layers/best_practices/bp_state.h`
- **Purpose:** Declares best-practices-specific substate types layered over core VVL state.
- **Important symbols/configuration:** `ImageSubState`, `RenderPassState`, `CommandBufferStateNV`, `CommandBufferSubState`, helper accessors `bp_state::SubState(...)`, callback vectors for deferred submit checks.
- **Dependencies:** Core state headers (`state_tracker/*`), BP constants (`bp_constants.h`), push-constant structures.
- **Integration role:** Contract surface between generic state-tracker events and BP feature code; defines what data later validators can rely on.
- **Risks:** Header is intentionally central and heavy; changes here can ripple broadly; empty `UnbindResources()` placeholder suggests technical debt/behavior ambiguity.
- **Study notes:** Keep this file in sync with overrides implemented in `bp_state.cpp`; mismatched declarations would silently reduce coverage.

## FILE: `sources/graphics/vulkan-validation-layers/layers/best_practices/bp_state_tracker.cpp`
- **Purpose:** Records post-call state for image memory requirement queries and sparse memory requirement queries.
- **Important symbols/configuration:** `RecordGetImageMemoryRequirementsState`, `memory_requirements_checked[]`, `get_sparse_reqs_called`, post-call hooks for `GetImageMemoryRequirements*` and sparse variants.
- **Dependencies:** `bp_state::SubState(image)` and Vulkan pNext parsing (`VkImagePlaneMemoryRequirementsInfo`).
- **Integration role:** Supplies historical flags used by BP validators that warn when binding occurs without prior requirement queries.
- **Risks:** Plane tracking is index-based (0/1/2) and depends on correct plane-aspect mapping; disjoint/non-disjoint path split must match spec evolution.
- **Study notes:** Verify all relevant alias/extension entry points are wired into these record paths.

## FILE: `sources/graphics/vulkan-validation-layers/layers/best_practices/bp_synchronization.cpp`
- **Purpose:** Implements synchronization-oriented best-practice checks for barriers, events, queue-family ownership transfers, and sync object counts.
- **Important symbols/configuration:** `CheckDependencyInfo`, `ValidateImageMemoryBarrier`, `ValidateAccessLayoutCombination`, `ValidateBufferMemoryBarrier`, `ValidateCmdPipelineBarrierImageBarrier`, event double-set warning, AMD/NVIDIA barrier-count/read-to-read/general-layout heuristics, maintenance9-aware QFOT warnings.
- **Dependencies:** Queue/device/command-buffer state, feature/support flags (`enabled_features.maintenance9`, `special_supported.has_maintenance9`), Vulkan dispatch for queue-family properties, BP substate for Z-cull checks.
- **Integration role:** Pre-call validators plus some post-call counters (`num_barriers_objects_`) feeding frame-level performance warnings.
- **Risks:** Access/layout allowlist is manually curated and can drift with new layouts/access bits; maintenance9 logic depends on accurate feature/support discovery.
- **Study notes:** When updating Vulkan versions, audit `ValidateAccessLayoutCombination` switch first; it is a likely stale-point.

## FILE: `sources/graphics/vulkan-validation-layers/layers/best_practices/bp_utils.cpp`
- **Purpose:** Shared vendor-gating helpers for BP checks.
- **Important symbols/configuration:** `GetVendorInfo`, `IsVendorCheckEnabled`, `VendorSpecificTag`, mapping from `BPVendorFlagBits` to option flags (`vendor_specific_*`) and names.
- **Dependencies:** `ValidationEnabled`, BP vendor enums/flags, `vvl::unordered_map`.
- **Integration role:** Small but central utility used by most BP warnings to conditionally enable checks and print `[Vendor]` tags.
- **Risks:** `VendorSpecificTag` uses a static mutable map without explicit synchronization; assumes caller environment tolerates this pattern.
- **Study notes:** If thread-safety issues appear, this static cache is a candidate for guard/lock or constexpr precomputed strings.

## FILE: `sources/graphics/vulkan-validation-layers/layers/best_practices/bp_utils.h`
- **Purpose:** Declares vendor utility APIs and generic subresource iteration helper.
- **Important symbols/configuration:** `IsVendorCheckEnabled`, `VendorSpecificTag`, templated `ForEachSubresource`.
- **Dependencies:** Image state (`vvl::Image`), image utility helpers (`GetEffectiveLayerCount`, `GetEffectiveLevelCount`), layer options.
- **Integration role:** `ForEachSubresource` is a core primitive used by BP state updates (image usage, Z-cull per-subresource stats, queue-family transfer bookkeeping).
- **Risks:** Assumes subresource ranges are valid/canonicalized by upstream validation; invalid ranges here could propagate bad indexing.
- **Study notes:** Useful entry point to understand per-layer/mip loops reused across many BP paths.

## FILE: `sources/graphics/vulkan-validation-layers/layers/best_practices/bp_video.cpp`
- **Purpose:** Adds sequencing checks around video session memory requirement queries before binding.
- **Important symbols/configuration:** `PreCallValidateGetVideoSessionMemoryRequirementsKHR`, `PreCallValidateBindVideoSessionMemoryKHR`, `memory_binding_count_queried`, `memory_bindings_queried`, `GetMemoryBindingCount`.
- **Dependencies:** `vvl::VideoSession` state tracked elsewhere.
- **Integration role:** Guards common “query count then query details then bind” API workflow; emits warnings when order is skipped.
- **Risks:** Warning-only behavior may be ignored by apps; relies on accurate session-side counters.
- **Study notes:** Inspect where `memory_binding_count_queried` and `memory_bindings_queried` are updated to validate full flow coverage.

## FILE: `sources/graphics/vulkan-validation-layers/layers/best_practices/bp_wsi.cpp`
- **Purpose:** WSI best-practice checks for display-plane query ordering, swapchain creation choices, present/acquire behavior, and frame-level submission hygiene.
- **Important symbols/configuration:** `ValidateGetPhysicalDeviceDisplayPlaneProperties`, `PreCallValidateCreateSwapchainKHR`, `PreCallValidateQueuePresentKHR`, `ManualPostCallRecordQueuePresentKHR`, warnings for missing capability/present-mode/format queries, swapchain sharing mode mismatch, double-buffering perf hint, maintenance1 pNext suggestion, Arm FIFO preference, `VK_SUBOPTIMAL_KHR` reporting.
- **Dependencies:** Instance/device/physical-device/swapchain state call-history (`WasUncalled`, `GetCallState`), vendor gates, global counters (`num_queue_submissions_`, `num_barriers_objects_`), per-frame pipeline usage cleanup.
- **Integration role:** Connects pre-surface query discipline with runtime present/acquire checks and end-of-frame BP counter reset.
- **Risks:** Some warnings are policy-oriented and app-dependent (e.g., FIFO preference, triple-buffer recommendation); call-state assumptions can be brittle across uncommon query sequences.
- **Study notes:** For debugging frame-level warnings, track where `num_queue_submissions_` increments and confirm reset happens only at intended frame boundary (`QueuePresentKHR`).

