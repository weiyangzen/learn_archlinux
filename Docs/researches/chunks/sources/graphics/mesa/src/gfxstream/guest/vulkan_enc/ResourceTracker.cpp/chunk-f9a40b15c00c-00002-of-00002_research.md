## `ResourceTracker.cpp` (chunk `f9a40b15c00c-00002-of-00002`) — Research Notes

### Purpose
This chunk implements late-stage `ResourceTracker` behavior for Vulkan guest/host mediation in gfxstream: queue submit synchronization bridging, descriptor template marshaling, platform-specific external-handle capability shaping, command buffer staging lifecycle, and global tracker/encoder plumbing.

### Important symbols and configuration
- `ResourceTracker::on_vkQueueSubmit(...)` (tail shown)
  - Prunes wait/signal semaphores tied to external OS sync objects before host submit.
  - Handles pre-submit waits (`sync fd`/Fuchsia events), performs host submit, then optionally `vkQueueWaitIdle` and signals external fence/event/fd.
- `pruneWaitSemaphores(...)`, `pruneSignalSemaphores(...)`, `vk_make_orphan_copy`, `vk_find_struct[_const]`
  - Core struct-chain and submit-info rewriting helpers.
- Android/Linux sync-fd path:
  - `mSyncHelper->wait/dup/close`, `goldfish_sync_signal`, `GFXSTREAM_ENABLE_GUEST_GOLDFISH`.
- Fuchsia path:
  - `ZX_EVENT_*`, koid trace flow (`TRACE_FLOW_*`).
- Descriptor template handling:
  - `initDescriptorUpdateTemplateBuffers`, `on_vkUpdateDescriptorSetWithTemplate`.
  - Builds per-template cached arrays (`imageInfos`, `bufferInfos`, `bufferViews`, inline uniform block storage), then copies user payload by `offset/stride`.
  - Batched mode switch: `mFeatureInfo.hasVulkanBatchedDescriptorSetUpdate`.
- Format/external memory property mediation:
  - `on_vkGetPhysicalDeviceFormatProperties2`, `on_vkGetPhysicalDeviceImageFormatProperties2`,
    `on_vkGetPhysicalDeviceExternalBufferProperties`, `on_vkGetPhysicalDeviceExternalSemaphoreProperties`.
  - Linux DRM modifier emulation (`DRM_FORMAT_MOD_LINEAR`) when host lacks extension.
  - Android AHB usage population and guardrails.
  - Fuchsia/Android handle-type filtering.
- Command buffer/deferred command path:
  - `supportsDeferredCommands()`, async GOOGLE entrypoints, staging alloc/free via coherent memory suballoc.
  - Topology reset helpers: `resetCommandBufferStagingInfo`, `resetCommandBufferPendingTopology`, pool clearing.
- Global/static plumbing:
  - Singleton `ResourceTracker::get()`, thread-local encoder getters, sequence number atomics (`nextSeqno/getSeqno`).

### Dependencies
- Vulkan core + many extensions (timeline semaphores, external memory/semaphore/buffer, DRM modifiers, Android/Fuchsia structs).
- gfxstream internals: `VkEncoder`, handle wrappers (`as_goldfish_*`), command staging stream, coherent memory allocator, feature flags.
- OS/platform facilities:
  - Android: native buffer/gralloc/AHB.
  - Linux: sync fds, DRM modifier constants.
  - Fuchsia: zircon events/koids.

### Integration role
- Acts as policy/control layer between guest Vulkan API usage and host encoder calls.
- Normalizes/filters API-visible capabilities to match emulated/real host support.
- Maintains correctness for async/deferred and cross-queue/command-buffer object topology.
- Centralizes platform quirks/workarounds (AHB layout behavior, timeline sync-fd limitations, DRM modifier emulation).

### Risks and correctness concerns
- Thread-safety caveat explicitly noted in `on_vkUpdateDescriptorSetWithTemplate` (“TODO: Make this thread safe”); lock is released before buffer population/use.
- Heavy reliance on feature flags and platform ifdefs can create divergent behavior and hard-to-test combinations.
- Submit path may force `vkQueueWaitIdle` for external sync signaling, potentially large performance cost and queue serialization.
- Manual memory management in descriptor template buffers (`new[]` fields) increases leak/dangling risk if lifecycle cleanup mismatches.
- External handle-type filtering logic is strict; mistakes can surface as false `VK_ERROR_FORMAT_NOT_SUPPORTED`/capability masking.

### Study notes
- Follow lifecycle of `info_VkDescriptorUpdateTemplate` to confirm allocation/free symmetry for all `new[]` buffers.
- Trace how `resetCommandBufferStagingInfo` interacts with secondary/primary relationships under repeated submit/reset cycles.
- Verify host/guest contract for external sync (`sync fd`, Fuchsia events, QSRI export) and where ownership/close responsibilities are enforced.
- Review performance implications of conditional `vkQueueWaitIdle` in queue submit path for workloads with many external semaphores/fences.
