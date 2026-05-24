# Research: sources/desktop/qtbase/src/gui/rhi/qrhid3d12.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/gui/rhi/qrhid3d12.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/gui/rhi/qrhid3d12.cpp/chunk-39f3ca8d6d20-00001-of-00002_research.md` |
| 2 | 262144-294783 | `Docs/researches/chunks/sources/desktop/qtbase/src/gui/rhi/qrhid3d12.cpp/chunk-39f3ca8d6d20-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-39f3ca8d6d20-00001-of-00002`

### `sources/desktop/qtbase/src/gui/rhi/qrhid3d12.cpp` (chunk `39f3ca8d6d20-00001-of-00002`)

**Purpose**
- Implements most of the Qt RHI Direct3D 12 backend (`QRhiD3D12`) lifecycle and command path: device/factory setup, capability detection, frame begin/end, passes, draw/dispatch, resource updates, and cleanup.
- Defines key backend subsystems used by the rest of RHI D3D12 resources: descriptor heaps/pools, deferred release queue, barrier generator, staging/readback areas, mipmap generators (2D and 3D), shader bytecode cache, memory allocator wrapper (D3D12MA or committed resources fallback).
- Starts graphics pipeline creation logic (chunk ends mid-function).

**Important symbols and configuration**
- Core classes: `QRhiD3D12`, `QD3D12Buffer`, `QD3D12Texture`, `QD3D12RenderBuffer`, `QD3D12TextureRenderTarget`, `QD3D12ShaderResourceBindings`, `QD3D12GraphicsPipeline`.
- Synchronization/frame model: `QD3D12_FRAMES_IN_FLIGHT`, per-frame command allocators, `fullFence/fullFenceEvent`, per-frame descriptor/staging heads.
- Env vars affecting behavior:
- `QT_D3D_MAX_FRAME_LATENCY`
- `QT_D3D_ADAPTER_INDEX`
- `QT_D3D_DEBUG_BREAK`
- `QT_D3D_STABLE_POWER_STATE`
- `QT_D3D_NO_SUBALLOC`
- `QT_RHI_LEAK_CHECK`
- Capability flags populated from `CheckFeatureSupport`: multiview, typed-casting texture views, VRS tiers/rates/tile size.
- Optional compile/runtime branches:
- PIX markers via `<pix.h>`
- DXC path for SM>=6 (`QRHI_D3D12_HAS_DXC`)
- Legacy `D3DCompile` path for older shader models
- Resource-state management is explicit and centralized via `QD3D12ResourceBarrierGenerator`.

**Dependencies**
- Native APIs: DXGI, D3D12, optional PIX, optional DXC interfaces/dlls.
- Qt internals: QRhi private abstractions, shader metadata (`QShader`, native binding maps), `QSystemError`, logging categories.
- Memory allocator: `D3D12MA` (with automatic fallback to committed resources).

**Integration role**
- This file is the backend implementation behind generic `QRhi` calls for D3D12.
- It bridges Qt’s cross-API resource model to D3D12-specific objects/states/descriptor tables/root signatures.
- It also supports interop with externally provided `ID3D12Device` / `ID3D12CommandQueue` via native handles.
- Shader resource binding integration relies on `QShader::NativeResourceBindingMap`; root signatures are generated at pipeline creation time to match translated HLSL register mappings.

**Risks and notable edge cases in this chunk**
- Potential ordering bug in `destroy()`: `adapterLuid` is zeroed before `QDxgiVSyncService::derefAdapter(adapterLuid)` call, which may deref the wrong adapter key.
- `QD3D12CpuDescriptorPool::allocate(count)` appears to `return` inside the loop that marks `count` bits, so for `count > 1` only one bit may be marked as used.
- Root signature size pressure is real (D3D12 256-byte limit), especially since samplers are emitted as separate descriptor-table root params.
- Descriptor-heap growth is dynamic; frequent growth triggers warnings and can imply performance instability.
- Resource-state correctness is heavily dependent on internal tracking and single-threaded usage assumptions.
- Device-loss handling is explicit in `Present()`, but many other failures return generic frame errors; recovery paths are limited.
- Several feature limitations are hardcoded (for example no ETC2/ASTC support, no depth resolve, no 1D mipmap generation path).

**Study notes**
- Next chunk should be checked for completion of graphics pipeline creation, compute pipeline creation, swapchain class/resource implementations, and any fixes around the two potential issues above.
- Good focal points for deeper review: deferred-release correctness across frame slots, SRB/root-signature parameter ordering contract, and dynamic descriptor heap rebinding behavior after growth.

### Chunk 2: `chunk-39f3ca8d6d20-00002-of-00002`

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
