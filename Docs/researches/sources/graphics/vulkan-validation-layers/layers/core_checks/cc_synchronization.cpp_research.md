# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_synchronization.cpp

Source group: `group-022020-bf756535e089`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_synchronization.cpp`

**Purpose**
- Implements most synchronization-focused `CoreChecks` validation paths for submits, semaphores, fences, events, barriers, render-pass/dynamic-rendering constraints, queue-family ownership transfers, and tensor barrier hooks.
- Converts Vulkan Valid Usage rules into concrete per-call checks and VUID-specific error logs.

**Important symbols/configuration**
- `SemaphoreSubmitState`: per-submit transient model for binary/timeline semaphore wait/signal legality (`binary_signaling_state`, `timeline_waits`, `timeline_signals`, `internal_semaphores`).
- `WaitEventSubmitInfo` / `WaitEvent2SubmitInfo` validation logic for event source stage consistency and queue mismatch.
- Stage/access validators: `ValidatePipelineStage`, `ValidateAccessMask`, `ValidateStageMaskHost`, `ValidateStageMasksAgainstQueueCapabilities`, `ValidatePipelineStageFeatureEnables`.
- Barrier pipeline: `ValidateBarriers`, `ValidateDependencyInfo`, `ValidateMemoryBarrier`, `ValidateImageBarrier`, `ValidateBufferBarrier`, queue-family checks.
- Render-pass-specific helper `RenderPassDepState` plus `ValidateRenderPassBarriers(...)`.
- Dynamic rendering checks: `ValidateDynamicRenderingBarriers*`, `ValidateDynamicRenderingPipelineStage`.
- Feature/extension gates used throughout: `enabled_features.synchronization2`, `maintenance8`, `timelineSemaphore`, `dynamicRenderingLocalRead`, `attachmentFeedbackLoopLayout`, `zeroInitializeDeviceMemory`; extensions like `vk_khr_swapchain_maintenance1`, `vk_khr_external_memory`, `vk_ext_queue_family_foreign`.

**Dependencies**
- Heavy reliance on state tracker objects (`vvl::Semaphore`, `Event`, `Fence`, `Image`, `Buffer`, `Tensor`, `RenderPass`, `CommandBuffer`, `Queue`, `Swapchain`).
- Uses sync utility layers (`sync_utils`, generated VUID/type maps, enum-string helpers) and `Location`/`LogObjectList` error infrastructure.
- Cross-file coupling with submit-time tracker (`submit_time_tracker`) and QFO global maps.

**Integration role**
- Central validation backend for many `PreCallValidate*` entry points (queue submits, command buffer sync commands, object create/destroy sync constraints).
- Bridges API-level validation and runtime state transitions by checking “would this submit/cmd be legal?” before record-time mutation.

**Risks**
- High regression risk from VUID mapping drift (many hardcoded VUID branches).
- Complex feature-conditional behavior (sync1 vs sync2, maintenance8, dynamic rendering) is easy to mis-handle.
- Large surface area means subtle copy/paste errors are plausible; e.g. in one sync2 render-pass path, `ValidateRenderPassPipelineStage(...)` is called with access masks for image barriers, which looks suspicious.
- Semaphore/present reuse rules are subtle; wrong assumptions can produce false positives/negatives.

**Study notes**
- Best reading path: submit semaphore validation flow (`ValidateSemaphoresForSubmit*`) -> barrier validation core (`ValidateDependencyInfo`/`ValidateMemoryBarrier`) -> render-pass/dynamic-rendering specializations.
- Track how `Location` is threaded to produce precise VUID+field diagnostics.
- Compare sync1 and sync2 paths side-by-side to understand intentional behavioral differences.

---

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_synchronization.h`

**Purpose**
- Declares synchronization helper structs used by submit-time validation in `cc_synchronization.cpp`.

**Important symbols/configuration**
- `SemaphoreSubmitState` API surface:
  - Binary checks: `CanWaitBinary`, `CanSignalBinary`, `ValidateBinaryWait`, `ValidateBinarySignal`.
  - Timeline checks: `CheckTimelineMaxDiff`, `CheckTimelineSignalTooSmall`, `ValidateTimelineWait`, `ValidateTimelineSignal`.
  - Unified wrappers: `ValidateWaitSemaphore`, `ValidateSignalSemaphore`.
- `WaitEventSubmitInfo` / `WaitEvent2SubmitInfo`:
  - Minimal per-submit carriers for event wait validation against known signaling state.

**Dependencies**
- Depends on `EventMap` and `EventSignalingStateMap` (noted TODO says temporary coupling).
- Forward-declared ties to `CoreChecks`, `Location`, and state tracker entities (`vvl::CommandBuffer`, `Queue`, `Semaphore`).

**Integration role**
- Provides the shared per-submit state model that lets `CoreChecks` validate multi-item submit batches consistently before mutating global semaphore/event state.

**Risks**
- Temporary `EventMap` dependency indicates ongoing refactor area; interface churn likely.
- Correctness depends on call ordering and consistent reuse of one `SemaphoreSubmitState` per submit command.

**Study notes**
- Treat this header as the contract for submit-phase sync validation; implementation details and VUID specifics live in `.cpp`.

---

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_tensor.cpp`

**Purpose**
- Implements tensor-specific validation (`VK_ARM_tensors` family): tensor creation/view creation, copy commands, destroy, descriptor capture data queries, protection-mode checks, and memory requirement query gating.

**Important symbols/configuration**
- `ValidateTensorFormatUsage(...)`: maps tensor usage bits to required format feature bits using queried `VkTensorFormatPropertiesARM`.
- `ValidateTensorCreateInfo(...)`: queue-family checks for concurrent sharing and usage/feature consistency.
- `PreCallValidateCreateTensorARM`, `PreCallValidateCreateTensorViewARM`, `PreCallValidateCmdCopyTensorARM`.
- Usage/memory/protection helpers: `ValidateTensorUsageFlags`, `ValidateProtectedTensor`, `ValidateUnprotectedTensor`.
- Feature gates: `enabled_features.tensors`, `descriptorBufferCaptureReplay`, `descriptorBufferTensorDescriptors`, `bufferDeviceAddressMultiDevice`, plus protected-memory behavior via `phys_dev_props_core11.protectedNoFault`.

**Dependencies**
- Uses physical-device dispatch queries (`DispatchGetPhysicalDeviceFormatProperties2Helper`, queue family properties helpers).
- Depends on tensor/cmd buffer state tracker types (`vvl::Tensor`, `TensorView`, `CommandBuffer`) and core logging/Location framework.

**Integration role**
- Extends core validation with ARM tensor object lifecycle + command validation, including descriptor-buffer interoperability checks and multi-device constraints.

**Risks**
- Rapidly evolving extension surface may cause VUID/feature-gate mismatch risk.
- Copy command validation is strict and assumption-heavy (`regionCount == 1`, offsets often must be zero); spec changes could require broad updates.
- Error-string helper usage around tensor feature flags should be reviewed for type-appropriate stringification consistency.

**Study notes**
- Good sequence: `ValidateTensorCreateInfo` -> tensor view creation rules -> copy-path validation, then descriptor capture checks.
- Pay attention to how tensor usage bits are validated twice: against format capabilities and against object-declared usage.

