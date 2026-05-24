## `sources/desktop/qtbase/src/gui/rhi/qrhimetal.mm` (chunk `9d3724bcccc4-00001-of-00002`)

### Purpose
Implements Qt RHI’s Metal backend core: device/queue init, capability reporting, frame lifecycle, resource creation/destruction, shader/pipeline setup, render/compute pass encoding, resource updates/readbacks, and advanced paths (tessellation, multiview, indexed indirect via Metal ICB).

### Important symbols and configuration
- `QRhiMetal`, `QRhiMetalData`: central backend object + shared state (device, queue, capture scope, release/readback queues, shader cache, ICB infra).
- Compile-time toggles:
  - `QRHI_METAL_DISABLE_BINARY_ARCHIVE`: disables practical use of `MTLBinaryArchive` despite API plumbing being present.
  - `QRHI_METAL_COMMAND_BUFFERS_WITH_UNRETAINED_REFERENCES`: uses `commandBufferWithUnretainedReferences`, shifting lifetime safety to backend bookkeeping.
- Resource data wrappers:
  - `QMetalBufferData`, `QMetalTextureData`, `QMetalRenderBufferData`, `QMetalSamplerData`, `QMetalShadingRateMapData`.
- Binding machinery:
  - `QMetalShaderResourceBindingsData`, `mapBinding(...)`, `enqueueShaderResourceBindings(...)`, `rebindShaderResources(...)`.
- Pipeline objects:
  - `QMetalGraphicsPipeline`/`QMetalGraphicsPipelineData` with tessellation sub-structure.
  - `QMetalComputePipeline`/`QMetalComputePipelineData`.
- Lifetime safety:
  - `DeferredReleaseEntry` union + `executeDeferredReleases(...)`.
  - Async readback queues + `finishActiveReadbacks(...)`.
- Feature/capability exposure:
  - `isFeatureSupported(...)`, `resourceLimit(...)`, platform/family gating (`supportsFamily`, OS macros).
- Format mapping:
  - `toMetalTextureFormat(...)` and many enum converters (`toMetal*`).

### Dependencies
- Qt internals: `qrhimetal_p.h`, `qrhimetal_icb_p.h`, `qshader_p.h`, QPA/Metal layer private headers.
- Apple frameworks: `Metal`, `QuartzCore`, `AppKit`/`UIKit`.
- Uses Objective-C++ manual retain/release (ARC explicitly forbidden).

### Integration role
- Backend implementation of QRhi API contracts:
  - Initialization/probing (`probe`, `create`, `destroy`).
  - Resource factories (`createBuffer`, `createTexture`, `createGraphicsPipeline`, etc.).
  - Command recording (`beginPass/endPass`, `beginComputePass/endComputePass`, `set*`, `draw*`, `dispatch`).
  - Frame orchestration (`beginFrame/endFrame`, offscreen frame handling, `finish`).
- Ties Qt shader metadata (`QShaderDescription`, native binding maps, extra buffer bindings) to Metal descriptors and encoder calls.
- Supports cross-feature behavior:
  - Tessellation emulation path (vertex+tess-control as compute, tess-eval+frag as render).
  - Multiview instance multiplication and per-view mask buffer.
  - Large indexed-indirect batches optionally moved to GPU-side ICB encode/execute.

### Risks and edge cases
- Lifetime correctness is critical due to unretained command buffers; deferred release/frame-slot synchronization must remain exact.
- Binary archive code exists but globally disabled; API reports cache feature support, so behavior may surprise integrators expecting actual Metal archive reuse.
- Tessellation path is complex and assumption-heavy (shader variant parity, binding-map consistency, struct matching); likely fragile under unusual shader layouts.
- ICB path uses heuristic threshold (`128`) and runtime shader compilation; failures silently fall back to CPU loop, affecting performance predictability.
- Multi-swapchain frame-slot waiting intentionally reduces concurrency for safety.
- Multiple platform-specific format and feature branches (macOS vs iOS/tvOS/visionOS, Apple GPU family checks) are high regression surface.
- Chunk ends mid-function (`QMetalComputePipeline::create`, `computeShaderLocalSiz...`), so compute pipeline completion/error paths are only partially visible.

### Study notes
- Trace in this order for onboarding:
  1. `beginFrame/endFrame` and semaphore model.
  2. `setShaderResources` + `enqueueShaderResourceBindings`.
  3. `enqueueResourceUpdates` + buffer/texture upload/readback paths.
  4. `QMetalGraphicsPipeline::create` (normal vs tessellation).
  5. `drawIndexedIndirect` ICB branch and fallback.
- Pay attention to `lastActiveFrameSlot` propagation; it underpins deferred destruction and safe buffer reuse.
- Verify behavior claims against chunk 2 for:
  - completion of compute pipeline creation,
  - swapchain/surface setup details,
  - any additional cleanup/error handling paths.
