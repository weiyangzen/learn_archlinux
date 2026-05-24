# Research: sources/graphics/mesa/src/gfxstream/guest/vulkan_enc/ResourceTracker.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gfxstream/guest/vulkan_enc/ResourceTracker.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gfxstream/guest/vulkan_enc/ResourceTracker.cpp/chunk-f9a40b15c00c-00001-of-00002_research.md` |
| 2 | 262144-332924 | `Docs/researches/chunks/sources/graphics/mesa/src/gfxstream/guest/vulkan_enc/ResourceTracker.cpp/chunk-f9a40b15c00c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f9a40b15c00c-00001-of-00002`

## CHUNK Research Notes — `sources/graphics/mesa/src/gfxstream/guest/vulkan_enc/ResourceTracker.cpp` (bytes 0–262144)

### Purpose
`ResourceTracker.cpp` is the guest-side Vulkan virtualization coordinator for gfxstream. In this chunk it:
- Tracks guest/host Vulkan handle lifetimes and metadata (`info_Vk*` maps).
- Rewrites/filters API behavior for virtualization correctness (extensions, memory requirements, external handles).
- Bridges platform-specific external memory/sync paths (Android AHB, Fuchsia sysmem/VMO/Zircon events, Linux dma-buf/sync_fd).
- Manages deferred command/descriptor submission and staging streams before queue submit.

### Important symbols and configuration
- `ResourceTracker` core responsibilities shown here:
  - Handle registration/unregistration (`register_*`, `unregister_*`).
  - API interceptors (`on_vk*`) for create/destroy/enumerate/memory/sync/descriptor/submit operations.
  - Capability/feature setup (`setupCaps`, `setupFeatures`, `streamFeatureBits`).
- Handle mapping macros:
  - `MAKE_HANDLE_MAPPING_FOREACH`, `DEFINE_RESOURCE_TRACKING_CLASS`, `CreateMapping`, `DestroyMapping`.
- Staging and encoder reuse:
  - `StagingInfo sStaging`, `syncEncodersForCommandBuffer`, `syncEncodersForQueue`, `flushStagingStreams`.
- Descriptor virtualization:
  - `CommandBufferPendingDescriptorSets`, `collectAllPendingDescriptorSetsBottomUp`, `commitDescriptorSetUpdates`.
  - Batched path gated by `mFeatureInfo.hasVulkanBatchedDescriptorSetUpdate`.
- External memory/sync transforms:
  - `on_vkAllocateMemory` large decision tree for import/export/dedicated/coherent paths.
  - `transformImageMemoryRequirements2ForGuest`, `transformBufferMemoryRequirements2ForGuest`.
- Extension exposure policy:
  - `on_vkEnumerateInstanceExtensionProperties`, `on_vkEnumerateDeviceExtensionProperties` explicitly filter and sometimes force-advertise extensions.
- Platform guards:
  - `VK_USE_PLATFORM_ANDROID_KHR`, `VK_USE_PLATFORM_FUCHSIA`, `LINUX_GUEST_BUILD`, `DETECT_OS_LINUX`, `HAVE_PERFETTO`.

### Dependencies
- Internal gfxstream/goldfish/virtio components:
  - `VkEncoder`, `CommandBufferStagingStream`, descriptor/memory virtualization helpers, `VirtGpuDevice`, goldfish private handle wrappers.
- Vulkan core and extension structs/functions (`vulkan_core.h`, many `vk_find_struct*` rewrites).
- Platform runtimes:
  - Android gralloc/AHardwareBuffer.
  - Fuchsia FIDL sysmem/control-device + Zircon handles/events/VMOs.
  - Linux dma-buf, DRM format modifiers, sync_fd handling.
- Optional tracing:
  - Perfetto (`HAVE_PERFETTO`) with guest/host async marker coupling.

### Integration role
- Sits between app-facing Vulkan calls and host Vulkan encoder submission.
- Caches host capability view, normalizes guest-visible behavior, and injects virtualization protocol calls (`*GOOGLE`, virtgpu execBuffer ops).
- Ensures resource/sync semantics remain usable for guest stacks (Mesa/WSI/ANGLE-like consumers), including emulation fallbacks when host feature gaps exist.

### Risks and sharp edges observed in this chunk
- Heavy platform-conditional logic increases divergence risk across Android/Fuchsia/Linux code paths.
- Multiple `abort()` paths on unsupported or unexpected states can hard-fail process instead of graceful Vulkan errors.
- Extension advertisement includes forced entries (e.g., memory-report workaround), which can drift from real capability and require careful downstream handling.
- Complex memory import/export path mixes Vulkan objects, OS handles, virtgpu blobs, and ownership transfer; leak/double-close risks are nontrivial.
- Locking + encoder calls are carefully interleaved; regressions may introduce deadlocks or use-after-unlock races.
- Descriptor virtualization path has NYI branches (`InlineUniformBlock`, acceleration structure pending writes abort).

### Study notes
- This is only chunk `00001/00002`; ending at `on_vkQueueSubmitTemplate` is partial, so submit/sync finalization logic is incomplete in this view.
- For deeper understanding, trace these flows end-to-end in next chunk:
  - `on_vkQueueSubmitTemplate` semaphore pruning and post-submit sync handling.
  - Descriptor batched update lifecycle (`validateAndApplyVirtualDescriptorSetAllocation`, `doEmulatedDescriptorWrite/Copy`).
  - Coherent memory lifecycle (`allocateCoherentMemory` ↔ `on_vkMapMemory` ↔ `on_vkFreeMemory`).
- Useful mental model: file combines three subsystems in one unit:
  - Handle/state database.
  - API interception/rewriting layer.
  - Transport-specific memory/sync bridge to host GPU.

### Chunk 2: `chunk-f9a40b15c00c-00002-of-00002`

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
