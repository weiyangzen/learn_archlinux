# Research: sources/desktop/qtbase/src/gui/rhi/qrhid3d11.cpp

Source group: `group-014392-861d183f9b7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/rhi/qrhid3d11.cpp`

**Purpose**
- Implements Qt RHI’s Direct3D 11 backend (`QRhiD3D11`) plus all D3D11-specific resource types (`QD3D11*`).
- Provides device/adapter selection, swapchain creation/resizing, frame lifecycle, command recording/execution, resource upload/readback, shader compilation/caching, and graphics/compute pipeline creation.
- Maps cross-backend QRhi abstractions to D3D11 immediate-context calls.

**Important symbols and configuration**
- Core backend: `QRhiD3D11::create/destroy/beginFrame/endFrame/finish`, `executeCommandBuffer`.
- Resource types: `QD3D11Buffer`, `QD3D11Texture`, `QD3D11RenderBuffer`, `QD3D11Sampler`, `QD3D11TextureRenderTarget`, `QD3D11SwapChain`.
- Binding/plumbing: `setShaderResources`, `updateShaderResourceBindings`, `bindShaderResources`, `resetShaderResources`, `mapBinding`.
- Shader paths: `compileHlslShaderSource`, `m_shaderCache`, `m_bytecodeCache`, `pipelineCacheData()/setPipelineCacheData()`.
- Upload/readback: `enqueueResourceUpdates`, `enqueueSubresUpload`, `finishActiveReadbacks`.
- Env/config knobs:
- `QT_D3D_NO_FLIP` toggles legacy swapchain model.
- `QT_D3D_MAX_FRAME_LATENCY` controls waitable-object latency cap.
- `QT_D3D_ADAPTER_INDEX` forces adapter selection.
- `QT_D3D_FLIP_DISCARD` is logged as obsolete/ignored.
- Uses `QRhiD3D11NativeHandles` for imported device/context or adapter LUID + feature-level hints.
- Requires `ID3D11DeviceContext1` support; fails otherwise.

**Dependencies**
- Windows/D3D stack: DXGI factory/swapchain APIs, D3D11 device/context/state objects, shader compiler (`D3DCompile` resolved dynamically), DirectComposition (optional), COM refcount discipline.
- Qt RHI internals: `QRhi`, `QRhiResourceUpdateBatchPrivate`, `QShader`, `QRhiBatchedBindings`, helper utilities in `qrhid3dhelpers_p.h`.
- Runtime services: `QDxgiVSyncService` and HDR probing (`QDxgiHdrInfo`) for pacing and display capabilities.

**Integration role**
- This is the backend glue between frontend QRhi API calls and actual GPU execution on D3D11.
- Owns per-frame command aggregation (`QD3D11CommandBuffer`) and deferred execution semantics.
- Centralizes backend capability reporting (`isFeatureSupported`, `resourceLimit`, sample counts, clip-space conventions), so upper Qt rendering layers branch on these values.

**Risks / sharp edges observed**
- `QRhiD3D11::destroy()` resets `adapterLuid` before `QDxgiVSyncService::derefAdapter(adapterLuid)`, so deref likely uses zeroed LUID instead of the active adapter.
- `QD3D11SwapChainTimestamps::destroy()` computes query index as `TIMESTAMP_PAIRS * i + j`, while creation/query paths use `2 * i + j`; mismatch risks wrong release indexing.
- `QRhiD3D11::endFrame()` has `Q_ASSERT(contextState.currentSwapChain = swapChainD);` assignment in assert expression (likely intended comparison), which is brittle and easy to misread.
- `QD3D11Texture::create()` 1D path sets debug name via `tex->SetPrivateData(...)` after creating `tex1D`; likely null dereference when object name is set.
- Dynamic buffer “fast path” (`beginFullDynamicBufferUpdateForCurrentFrame`) bypasses `dynBuf`; mixing with batch updates can desynchronize host mirrors (comment warns explicitly).
- UAV/SRV hazards are handled by aggressive unbinding in `resetShaderResources`; correctness is prioritized over minimal state churn.

**Study notes**
- Read flow in this order: backend init (`create`) -> swapchain (`createOrResize`) -> frame loop (`beginFrame/endFrame`) -> command execution switch (`executeCommandBuffer`).
- For binding behavior, focus on `updateShaderResourceBindings` + `bindShaderResources` macros; this is where SPIR-V-style bindings are mapped to native D3D registers and dynamic offsets are applied.
- For performance investigation, hotspots are shader compile/cache, SRV/UAV reset churn, and per-frame map/unmap for dynamic buffers.
- For feature parity questions, `isFeatureSupported` and `resourceLimit` are the authoritative backend contract points.

