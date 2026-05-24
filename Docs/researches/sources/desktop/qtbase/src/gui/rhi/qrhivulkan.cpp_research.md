# Research: sources/desktop/qtbase/src/gui/rhi/qrhivulkan.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/gui/rhi/qrhivulkan.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/gui/rhi/qrhivulkan.cpp/chunk-27685bfd4b50-00001-of-00002_research.md` |
| 2 | 262144-397056 | `Docs/researches/chunks/sources/desktop/qtbase/src/gui/rhi/qrhivulkan.cpp/chunk-27685bfd4b50-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-27685bfd4b50-00001-of-00002`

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

### Chunk 2: `chunk-27685bfd4b50-00002-of-00002`

## CHUNK Notes — `sources/desktop/qtbase/src/gui/rhi/qrhivulkan.cpp` (bytes `262144-397056`)

### Scope
This chunk is a late-file implementation block for Qt RHI’s Vulkan backend. It starts in the middle of shader resource binding application logic and covers command recording, resource wrappers (`QVk*`), pipeline creation, render pass compatibility, texture/swapchain render target setup, and swapchain surface/format negotiation.

### Purpose
- Translate high-level `QRhi*` API objects and states into Vulkan objects/commands.
- Maintain per-frame resource binding/state tracking to avoid redundant descriptor writes and binds.
- Build/destroy Vulkan resources with deferred release semantics.
- Support both direct command emission to secondary command buffers and deferred command marshaling into `QVkCommandBuffer::commands`.
- Configure graphics/compute pipelines from Qt pipeline descriptors and baked SPIR-V shaders.
- Manage swapchain and framebuffer construction, including HDR/sRGB and optional shading-rate/multiview paths.

### Important symbols and configuration
- Core classes in this chunk: `QRhiVulkan`, `QVkBuffer`, `QVkTexture`, `QVkSampler`, `QVkRenderBuffer`, `QVkRenderPassDescriptor`, `QVkTextureRenderTarget`, `QVkShaderResourceBindings`, `QVkGraphicsPipeline`, `QVkComputePipeline`, `QVkCommandBuffer`, `QVkSwapChain`.
- Per-frame model:
  - `QVK_FRAMES_IN_FLIGHT`
  - `currentFrameSlot`
  - per-slot descriptor sets, dynamic buffers, staged uploads.
- Descriptor/binding change detection:
  - resource identity via `m_id` + `generation`
  - `rewriteDescSet`, `forceRebind`, `currentSrbGeneration`.
- Resource hazard handling in-pass:
  - `QRhiPassResourceTracker`
  - ad-hoc memory barriers for storage image/buffer write-after-write/read-after-write cases.
- Feature/capability gates:
  - `caps.drawIndirectMulti`, `caps.debugUtils`, `caps.renderPass2KHR`, `caps.imageBasedShadingRate`, `caps.perDrawShadingRate`, `caps.vertexAttribDivisor`, `caps.texture3DSliceAs2D`, `caps.multiView`.
- Compile-time extension guards:
  - `VK_EXT_debug_utils`
  - `VK_KHR_fragment_shading_rate`
  - `VK_EXT_vertex_attribute_divisor`
  - Vulkan 1.1 related (`VK_VERSION_1_1`)
  - platform-specific (`Q_OS_DARWIN`, `Q_OS_WIN`, Wayland block).
- Enum mapping helpers (`toVk*`) convert Qt RHI enums to Vulkan constants for buffers, sampler modes, shader stages, vertex formats, topology, cull/front-face, blend/depth/stencil ops, descriptor types.

### Dependencies
- Vulkan core API (`Vk*` types/functions).
- Vulkan Memory Allocator (VMA): `vmaCreateBuffer`, `vmaCreateImage`, `vmaMapMemory`, `vmaFlushAllocation`, naming helpers.
- Qt RHI abstractions (`QRhi*`), shader system (`QShader`, SPIR-V baked variants), and window/surface integration (`QVulkanInstance`).
- Optional Windows HDR path via DXGI helper (`dxgiHdrInfo` usage).
- Internal helpers not defined in this chunk but relied on heavily: descriptor set updates, pass resource tracking registration, swapchain recreation/release, render pass construction helpers.

### Integration role
- This is the backend “execution layer” where frontend-agnostic RHI commands become Vulkan-specific objects and command stream entries.
- It bridges:
  - `QRhiShaderResourceBindings` ↔ Vulkan descriptor set layouts/sets.
  - `QRhiGraphicsPipeline/QRhiComputePipeline` ↔ Vulkan pipeline layouts/pipelines.
  - `QRhiTextureRenderTarget/QRhiSwapChain` ↔ Vulkan image views, framebuffers, render pass compatibility.
- It enforces resource lifecycle registration/unregistration and defers destruction through a release queue keyed by last active frame slot.

### Risks and edge cases observed
- Barrier logic is localized and conservative for storage resources; correctness depends on full tracker coverage and stage/access mapping accuracy.
- `beginExternal()` inside a pass only works when secondary CB mode is enabled; otherwise it warns and no-op behavior may surprise callers.
- `QVkTexture::createFrom()` trusts caller-provided native image layout (`src.layout`), so incorrect external layout tracking can cause hazards.
- Many paths warn and continue with fallback (formats, unsupported rates/features), which can mask degraded behavior if callers ignore warnings.
- Dynamic buffer “full update” fast path explicitly warns about unexpected results if mixed with update-batch based writes.
- Multiview/shading-rate/depth-resolve setup has many conditional attachment permutations; compatibility depends on matching render pass descriptor creation.

### Study notes
- For full understanding, pair this chunk with earlier definitions of:
  - `updateShaderResourceBindings()`
  - `trackedRegisterBuffer/Texture()`
  - `TransitionPassResources` command handling
  - swapchain recreation internals and render pass builders.
- Good trace path for debugging draw issues:
  1. `setShaderResources()` descriptor rewrite/rebind decisions
  2. `setVertexInput()` slot/buffer state
  3. pipeline creation (`QVkGraphicsPipeline::create`)
  4. framebuffer/render pass compatibility checks (`QVkRenderPassDescriptor::isCompatible`).
- Good trace path for resource lifetime issues:
  1. `create()/destroy()` of `QVkBuffer/QVkTexture/...`
  2. `lastActiveFrameSlot` propagation
  3. deferred release queue consumption timing.
