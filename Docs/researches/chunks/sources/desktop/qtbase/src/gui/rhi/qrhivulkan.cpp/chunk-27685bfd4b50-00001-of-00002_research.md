## `sources/desktop/qtbase/src/gui/rhi/qrhivulkan.cpp` (chunk `0-262144`, partial)

### Purpose
Implements the Vulkan backend of Qt’s Rendering Hardware Interface (`QRhiVulkan`), covering initialization, device/queue/allocator setup, swapchain lifecycle, render/compute pass recording, resource upload/readback, synchronization/barriers, and capability reporting.  
This chunk includes file start through a **truncated** `setShaderResources()` implementation.

### Important symbols and configuration
- Core class/lifecycle:
  - `QRhiVulkan::create()`, `destroy()`, `finish()`
  - `beginFrame()/endFrame()`, `beginOffscreenFrame()/endOffscreenFrame()`
- Vulkan/VMA bootstrap:
  - `VMA_IMPLEMENTATION`, dynamic proc hooks (`wrap_vkGetInstanceProcAddr`, `wrap_vkGetDeviceProcAddr`)
  - allocator creation with `VMA_ALLOCATOR_CREATE_EXTERNALLY_SYNCHRONIZED_BIT`
- API selection/capability discovery:
  - `preferredInstanceExtensions()`
  - `preferredExtensionsForImportedDevice()`
  - feature chains (`VkPhysicalDeviceFeatures2`, Vulkan 1.1/1.2/1.3 structs, extension feature structs)
- Renderpass/swapchain:
  - `createDefaultRenderPass()`, `createOffscreenRenderPass()`
  - `RenderPass2SetupHelper` (KHR renderpass2, depth-stencil resolve, shading-rate attachment)
  - `recreateSwapChain()`, `releaseSwapChainResources()`
- Resource/sync machinery:
  - `enqueueResourceUpdates()`, `executeDeferredReleases()`, `finishActiveReadbacks()`
  - `trackedBufferBarrier()`, `trackedImageBarrier()`, `recordTransitionPassResources()`
  - `QRhiPassResourceTracker` integration
- Format/conversion helpers:
  - `toVkTextureFormat()`, `swapchainReadbackTextureFormat()`, aspect/depth/stencil helpers
- Pipeline cache persistence:
  - `pipelineCacheData()`, `setPipelineCacheData()` with strict header/device/UUID validation
- Environment-driven behavior:
  - `QT_RHI_LEAK_CHECK` (release leak logging opt-in)
  - `QT_VK_PHYSICAL_DEVICE_INDEX` (physical device selection)
  - `QT_VULKAN_DEVICE_EXTENSIONS` (extra device extension requests)

### Dependencies
- Qt internals: `qrhivulkan_p.h`, `QVulkanInstance/Functions/DeviceFunctions`, `QWindow`, `QVulkanDefaultInstance`, `QRhi*` resource types.
- Vulkan API + extension entry points (swapchain, debug utils, fragment shading rate, device fault).
- Third-party allocator: `vk_mem_alloc.h` (VMA), tightly integrated for buffers/images/readbacks.
- Platform-specific path: Windows DXGI LUID (`QDxgiHdrInfo`) for adapter correlation.

### Integration role
This is the backend execution engine beneath higher-level Qt Quick/QRhi users:
- Converts QRhi commands to Vulkan commands.
- Owns frame-slot based synchronization and deferred destruction safety.
- Bridges imported native Vulkan handles and Qt-managed resources.
- Centralizes feature negotiation so upper layers query `isFeatureSupported()/resourceLimit()` uniformly across backends.

### Risks and edge cases visible in this chunk
- Complex barrier/state tracking: correctness depends on `usageState` + `QRhiPassResourceTracker`; subtle hazards possible if a path misses registration.
- Imported `VkDevice` path assumes capabilities/extensions then degrades if proc lookup fails; can mask misconfiguration until runtime.
- `globalVulkanInstance` static used for VMA proc resolution implies global mutable state assumptions.
- Swapchain/platform quirks handled heuristically (alpha mode, present mode, stereo bugs); portability remains sensitive.
- Extensive device-loss handling exists, but many operations remain failure-prone under memory pressure (`VK_ERROR_OUT_OF_DEVICE_MEMORY`).
- Command buffer mode split (inline vs secondary for external content) increases behavioral complexity.

### Study notes
- Read this with `qrhivulkan_p.h` for struct/layout context (`QVk*` wrappers, command enums, deferred release entries).
- Follow the frame timeline first (`beginFrame -> prepareNewFrame -> recordPrimaryCommandBuffer -> endFrame`) before per-resource details.
- Pay attention to where barriers are deferred vs emitted immediately:
  - Immediate for some transfer/compute hazards.
  - Deferred via `TransitionPassResources` right before pass begin.
- Chunk ends mid-`setShaderResources()`; descriptor rewrite logic and remaining bind-time tracking continue in next chunk.
