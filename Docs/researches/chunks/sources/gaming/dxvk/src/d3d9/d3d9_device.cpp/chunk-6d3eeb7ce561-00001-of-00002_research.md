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
