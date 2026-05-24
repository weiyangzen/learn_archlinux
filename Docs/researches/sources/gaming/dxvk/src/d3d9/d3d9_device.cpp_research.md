# Research: sources/gaming/dxvk/src/d3d9/d3d9_device.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/dxvk/src/d3d9/d3d9_device.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/dxvk/src/d3d9/d3d9_device.cpp/chunk-6d3eeb7ce561-00001-of-00002_research.md` |
| 2 | 262144-350665 | `Docs/researches/chunks/sources/gaming/dxvk/src/d3d9/d3d9_device.cpp/chunk-6d3eeb7ce561-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6d3eeb7ce561-00001-of-00002`

## CHUNK Notes: `sources/gaming/dxvk/src/d3d9/d3d9_device.cpp` (bytes 0-262144, chunk 1/2)

### Purpose
This chunk implements the core of `D3D9DeviceEx`, the main D3D9 runtime object in DXVK’s D3D9 layer. It translates D3D9 API calls into DXVK/Vulkan work, tracks D3D9 state, manages resources, and emits command-stream (`EmitCs`) operations to the backend context/thread.

### Important symbols and configuration
- `D3D9DeviceEx` constructor/destructor:
  - Initializes shader/constant layouts, feature-dependent behavior, command submission state, fixed-function shader modules, resource initializer/converter, and dirty flags.
  - Feature gates include robustness2, graphics pipeline library, depth-bias-control, feedback-loop layout support.
- State tracking:
  - `m_state` holds render states, shaders, textures, vertex/index bindings, viewport/scissor, transforms, lights, etc.
  - `m_dirty` flags drive incremental rebinding (`Framebuffer`, `BlendState`, `DepthStencilState`, `RasterizerState`, `Fog*`, `FF*`, etc.).
- Constant handling:
  - `DetermineConstantLayouts`, `CreateConstantBuffers`, `UploadConstants`, `UploadSoftwareConstantSet`.
  - Optimizes constant uploads using shader constant usage metadata and robustness/alignment checks.
- Resource counters and loss/reset behavior:
  - `m_losableResourceCounter` is incremented for default-pool resources and checked in `Reset` for non-Ex behavior.
- Hazard tracking:
  - `UpdateActiveHazardsRT/DS`, `EmitFeedbackLoopBarriers`, texture/render-target overlap detection, unresolvable hazard handling.
- Upload/staging helpers:
  - `AllocUPBuffer`, `AllocStagingBuffer`, `ThrottleAllocation`, `UpdateTextureFromBuffer`, `LockImage/UnlockImage`, `LockBuffer/UnlockBuffer`, `FlushBuffer`.

### Dependencies and integration role
- Local D3D9 modules:
  - Textures/surfaces/buffers (`d3d9_texture`, `d3d9_buffer`, `d3d9_common_texture`), shaders, declarations, swapchain, stateblocks, queries, format helpers, caps/options.
- DXVK core:
  - `DxvkDevice`, `DxvkContext`, buffers/images/views, staging allocator, command submission and fences.
- Integration role:
  - This file is effectively the D3D9 API execution engine. Most public COM methods either validate/track D3D9 semantics or enqueue Vulkan-compatible work on the CS thread.

### Behavioral highlights in this chunk
- Device lifecycle/API surface:
  - Implements many IDirect3DDevice9/9Ex methods: creation APIs, reset/present paths, render-state/shader binding, draw calls, lock/unlock paths, and several Ex stubs.
- D3D9 compatibility quirks:
  - Preserves many app/driver quirks (D3D8 compatibility mode, ATOC/RESZ/CENT hacks, permissive/odd legacy behavior in lock/discard/state validation).
- Draw submission:
  - `DrawPrimitive`, `DrawIndexedPrimitive`, `*UP` variants, `ProcessVertices` path (SWVP emulation via geometry shader when supported).
  - Per-draw uploads for dynamic/sysmem streams/index buffers with rebasing of draw parameters.
- Resource update and copies:
  - `UpdateSurface`, `UpdateTexture`, `GetRenderTargetData`, `StretchRect`, `ColorFill` handle format, rect/block alignment, resolve/blit/copy fallback logic.
- Framebuffer assembly:
  - `BindFramebuffer` filters invalid/mismatched RT/DS bindings, handles hazards and readonly depth behavior, then binds render targets.
- Synchronization/flush:
  - `ConsiderFlush`, `Flush`, `ExecuteFlush`, `WaitForResource`, sequence/fence tracking for CPU/GPU correctness and memory pressure control.

### Risks and edge cases
- Complexity risk:
  - Heavy branching for legacy compatibility and vendor hacks increases regression risk when touching validation or state transitions.
- Hazard correctness:
  - RT/DS sampling-vs-writing overlap logic is subtle; mistakes can cause undefined rendering or performance cliffs.
- Lock/update semantics:
  - `DISCARD/NOOVERWRITE/READONLY/DONOTWAIT` behavior is intentionally nontrivial and often differs from docs to match real drivers.
- Partial conversion path:
  - Format-converter path logs limitations (no subrect conversion); callers expecting partial updates may get degraded behavior.
- Stubs/no-ops:
  - Several Ex methods are stubbed (`ComposeRects`, GPU thread priority, residency check, patches), which may affect edge-case app compatibility.

### Study notes
- This chunk ends mid-function (`GetAlphaTestPrecision`), so render-state binding and draw pipeline details are incomplete.
- For full understanding, continue with chunk 2 focusing on:
  - Remaining fixed-function/spec-constant plumbing.
  - Any final bind/update/prepare-draw paths.
  - End-of-file helper methods and unresolved TODO/stub handling.

### Chunk 2: `chunk-6d3eeb7ce561-00002-of-00002`

## CHUNK Notes: `sources/gaming/dxvk/src/d3d9/d3d9_device.cpp` (bytes 262144–350665)

### Purpose
This chunk covers late-stage `D3D9DeviceEx` execution plumbing: converting D3D9 runtime state into Vulkan/DXVK bindings right before draw, maintaining shader/sampler/spec-constant state, handling reset/swapchain/device-loss flows, and validating shared resources.

### Important symbols / configuration
- `PrepareDraw(...)`: central pre-draw state sync path (uploads, dirty-flag resolution, shader constants, FF/programmable shader branching, spec constant updates, VB/IB binding).
- Sampler/texture binding path:
  - `BindSampler`, `BindTexture`, `UnbindTextures`, `UndirtySamplers`, `UndirtyTextures`, `EnsureSamplerLimit`.
  - Tracks sampler pressure with `m_samplerBindCount`, `m_lastSamplerStats`, and may force CS/GPU synchronization.
- Shader creation/validation:
  - `CreateShaderModule(...)` runs `D3D9ShaderAnalysis`, SM version/cap checks, immediate-constant limit checks, MD5-based shader keying, and module cache lookup via `m_shaderModules`.
  - `InitShaderOptions()` toggles compile flags (`SemanticIo`, sample-rate shading, FP16, sampler spec behavior).
- Fixed-function emulation:
  - `BuildFFKeyVS`, `UpdateFixedFunctionVS`, `BuildFFKeyFS`, `UpdateFixedFunctionPS`.
  - Supports both specialized FF shaders and ubershader mode (`ffUbershaderVS/FS`) with heavy use of specialization constants.
- Specialization constant management:
  - `Update*Spec(...)` helpers + `BindSpecConstants()` emit graphics spec constants and mirror them into `m_specBuffer` when graphics pipelines are active.
- Reset/device lifecycle:
  - `ResetState`, `ResetSwapChain`, `InitialReset`, `NotifyFullscreen`, `NotifyWindowActivated`.
  - Reinitializes large render/sampler/texture-stage state surface and resets bindings.
- Resource sharing validation:
  - `ValidateSharedTexture`, `ValidateSharedBuffer` using `D3DKMTQueryResourceInfo`/`D3DKMTOpenResource2`.

### Dependencies
- DXVK/Vulkan core objects: `DxvkContext`, `m_dxvkDevice`, `DxvkSamplerKey`, `DxvkShader`, Vulkan enums/structs.
- D3D9 wrappers: `D3D9CommonTexture`, `D3D9CommonBuffer`, `D3D9Surface`, `D3D9SwapChainEx`, shader/decl objects.
- Shader frontend: `dxbc_spv` analysis + hashing utilities.
- OS/driver interop: Windows D3DKMT APIs for shared handle validation.
- Internal synchronization/queueing: CS thread sequencing, fences, `EmitCs(...)`, flush policies.

### Integration role
This is a high-centrality integration layer between D3D9 app-visible state and DXVK execution:
- Main thread mutates D3D9 state/dirty flags.
- CS thread receives compact commands/resources via `EmitCs`.
- Shader permutations and FF emulation are decided here, then bound as Vulkan pipeline inputs/spec constants.
- Reset and swapchain paths ensure state consistency across device transitions.

### Risks / edge cases
- Sampler pool exhaustion can degrade into full CS/GPU waits (`EnsureSamplerLimit`), causing severe stalls.
- Shader validation is strict; unusual bytecode or cap mismatches return `D3DERR_INVALIDCALL`.
- FF shader key/spec-constant combinatorics are complex; regressions can be subtle (stage disable rules, temp register behavior, projected coord handling).
- `ValidateSharedTexture/Buffer` intentionally returns `true` on some failure paths (“ignore failures for legacy Proton”), trading strict safety for compatibility.
- Reset logic touches many states; omissions or ordering mistakes can cause hard-to-debug post-reset rendering bugs.

### Study notes
- Trace `PrepareDraw` as the canonical “what gets bound when” path.
- Study dirty-flag ownership (`m_dirty`, texture/sampler tracking masks) to understand update minimality.
- Compare ubershader vs specialized FF path behavior, especially spec constant packing for texture stages.
- Follow CS sequence tracking (`GetCurrentSequenceNumber`, fence waits) for mapping/sync correctness and deadlock avoidance.
