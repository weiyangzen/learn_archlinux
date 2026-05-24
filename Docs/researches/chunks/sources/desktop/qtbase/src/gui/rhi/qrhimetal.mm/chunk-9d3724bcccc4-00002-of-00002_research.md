## Chunk Notes: `sources/desktop/qtbase/src/gui/rhi/qrhimetal.mm` (chunk `...00002-of-00002`)

### Purpose (from this chunk)
This section implements key runtime pieces of Qt’s Metal RHI backend:
- Compute pipeline finalization and caching (`QMetalComputePipeline` path in this snippet).
- Command buffer state reset/native handle exposure (`QMetalCommandBuffer`).
- Swapchain lifecycle, format/HDR selection, layer setup, and resize handling (`QMetalSwapChain`).

### Important symbols and configuration
- `QMetalCommandBuffer::{resetState, resetPerPassState, resetPerPassCachedState}`: clears all pass/pipeline/SRB/vertex/index cached state between passes/frames.
- `QMetalSwapChain::createOrResize()`:
  - Validates `QSurface::MetalSurface`.
  - Binds `CAMetalLayer`, sets `pixelFormat`, HDR colorspace, alpha/opacity flags, vsync flag (macOS), `framebufferOnly`, `drawableSize`.
  - Rebuilds per-frame semaphores, MSAA textures, and syncs render-target wrapper metadata.
- `QMetalSwapChain::chooseFormats()`:
  - Maps Qt swapchain format choices (`SDR`, `HDR10`, `HDRExtended*`) to Metal pixel formats.
- `QMetalSwapChain::hdrInfo()`:
  - Queries platform EDR/headroom from `NSScreen`/`UIScreen`.
- Compute pipeline creation path:
  - Uses shader cache (`MAX_SHADER_CACHE_ENTRIES` eviction by full clear).
  - Builds `MTLComputePipelineDescriptor`, optionally seeds/adds binary archive for pipeline cache data.
  - Handles SPIRV-Cross “buffer size buffer” via `extraBufferBindings[MslBufferSizeBufferBinding]` and allocates `QMetalBuffer`.

### Dependencies and platform bindings
- Apple APIs: `MTL*`, `CAMetalLayer`, `CALayer`, `NSView/NSScreen` (macOS), `UIView/UIScreen` (iOS), GCD semaphores.
- Qt RHI abstractions: `QRhiMetal`, `QRhiSwapChain`, `QRhiRenderPassDescriptor`, `QRhiRenderBuffer`, `QShaderDescription`, `QShaderPrivate`.
- Thread-sensitive layer access is acknowledged (`layerForWindow` comment warns about main-thread UI checker).

### Integration role
- Bridges Qt’s cross-platform render graph/resource model to Metal runtime objects.
- Keeps frame pacing/synchronization via per-slot semaphores and frame slots.
- Ensures swapchain/render-target metadata stays coherent with layer drawable size and sample count.
- Hooks into pipeline cache persistence through Metal binary archive helpers.

### Risks / edge cases visible here
- Potential CoreFoundation leak risk: `CGColorSpaceCreateWithName(...)` results assigned repeatedly without visible `CGColorSpaceRelease`.
- Shader cache eviction is coarse (full cache purge at limit), which may cause pipeline recompilation spikes.
- Depth-stencil mismatch handling is mostly warnings; non-`UsedWithSwapChainOnly` mismatches can proceed in problematic states.
- Semaphore logic relies on strict frame-slot discipline; misuse could stall.

### Study notes
- Trace resource lifetime across `createOrResize()` and `destroy()` (notably deferred MSAA texture release queue).
- Follow binary archive methods (`trySeeding...` / `add...`) to understand cache persistence behavior.
- Inspect where `QRhiSwapChainProxyData` is populated to confirm thread-safe layer acquisition path.

