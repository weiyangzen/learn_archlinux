## `sources/desktop/qtbase/src/gui/rhi/qrhid3d12.cpp` (chunk `262144-294783`, partial file view)

### Purpose
This chunk covers core D3D12 backend lifecycle paths in Qt RHI:
- Finalization of graphics PSO creation (state stream assembly + `CreatePipelineState`).
- Full compute pipeline lifecycle (`QD3D12ComputePipeline` create/destroy).
- Render pass descriptor compatibility/serialization (`QD3D12RenderPassDescriptor`).
- Swapchain/render-target wrappers and major swapchain create/resize logic (`QD3D12SwapChain`), including HDR, stereo, DirectComposition, MSAA, fences, and DXGI integration.

### Important symbols / configuration
- Graphics PSO stream config includes rasterizer, depth/stencil, blend, RT/DS formats, sample desc/mask, and optional view instancing (`m_multiViewCount`).
- Compute pipeline compile path:
  - Shader bytecode cache (`shaderBytecodeCache`) keyed by shader stage.
  - Optional debug compile flag via `CompileShadersWithDebugInfo` -> `HlslCompileFlag::WithDebugInfo`.
  - Root signature from shader resource bindings (`createRootSignature`).
- Renderpass descriptor compatibility is format-driven (`colorAttachmentCount`, `colorFormat[]`, `hasDepthStencil`, `dsFormat`, `hasShadingRateMap`).
- Swapchain format policy:
  - Defaults: `DXGI_FORMAT_R8G8B8A8_UNORM` / `_SRGB`.
  - HDR modes map to FP16 (`HDRExtendedSrgbLinear`) or 10-bit (`HDR10`) plus matching color spaces.
- Present behavior flags:
  - `NoVSync` affects `swapInterval`, tearing flag, and frame-latency waitable object usage.
- MSAA path creates separate render-target resources via D3D12MA allocator and RTVs.

### Dependencies
- D3D12/DXGI COM APIs (`ID3D12PipelineState`, `IDXGISwapChain3`, fences, RTV creation).
- Qt RHI backend abstractions (`QRhiD3D12`, resource pools, deferred release queue).
- HDR/VSync helpers (`QDxgiHdrInfo`, `QDxgiVSyncService`).
- D3D12 Memory Allocator wrapper (`rhiD->vma.createResource`).

### Integration role
This is the backend glue between high-level `QRhi*` objects and concrete D3D12 objects:
- Pipelines and root signatures are pooled and generation-tracked.
- Swapchain buffers/RTVs/MSAA resources are rebuilt on resize and registered in backend pools.
- Renderpass descriptors encode pipeline compatibility constraints used by higher-level render target/pipeline setup.

### Risks / edge cases
- Multi-view mask uses bit shifting (`1 << i`): correctness depends on `m_multiViewCount` staying within mask width.
- Depth-stencil/sample-count or size mismatches only warn; rendering may proceed with undefined/incorrect results.
- HDR request may silently fall back to SDR after warning.
- Device-loss detection is handled for swapchain create/resize, but caller recovery path is external to this chunk.
- DirectComposition path forces premultiplied alpha and stretch scaling, which may alter expected presentation behavior.

### Study notes
- Follow resource ownership carefully: many objects are pool-managed or deferred-released rather than directly freed.
- For debugging pipeline failures, inspect root signature creation + shader bytecode cache path first, then PSO creation HRESULT logs.
- Swapchain behavior is heavily flag/format dependent; test matrix should include SDR/HDR, vsync/tearing, stereo, MSAA, and alpha-composited windows.
