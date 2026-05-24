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
