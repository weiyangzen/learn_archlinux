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
