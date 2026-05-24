# Research: sources/gaming/dxvk/src/d3d11/d3d11_context.cpp

Source group: `group-017797-52afcda8ba0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/d3d11/d3d11_context.cpp`

**Purpose**
- Core D3D11 context implementation for DXVK (`D3D11CommonContext<ContextType>`), shared by immediate and deferred contexts.
- Translates high-level D3D11 API calls into backend DXVK/Vulkan command submissions (`EmitCs`, `EmitCsCmd`) while tracking D3D11 state, hazards, and resource lifetime/sequence numbers.

**Important symbols / configuration**
- `D3D11CommonContext<ContextType>`: central class; explicitly instantiated for `D3D11DeferredContext` and `D3D11ImmediateContext`.
- State + dirty tracking:
  - `m_state.*` (`ia`, `om`, `rs`, `so`, `cbv/srv/uav/samplers`, `lazy`).
  - Lazy binding pipeline: `Dirty*`, `ApplyDirty*`, `HasDirty*`, `DebugLazyBinding`.
- Backend command path:
  - `EmitCs`, `EmitCsCmd`, `m_csChunk`, `m_csData`, `AllocCsChunk()`.
- Resource/copy/update helpers:
  - `CopyBuffer`, `CopyImage`, `UpdateBuffer`, `UpdateTexture`, `UpdateImage`, `UpdateResource`.
- Hazard handling:
  - `TestRtvUavHazards`, `TestSrvHazards`, `Resolve*Hazards`, overlap checks before binding.
- Device options/flags used:
  - `cachedDynamicResources`, `maxTessFactor`, `disableMsaa`, `exposeDriverCommandLists`.
- Sparse/tiled resources:
  - `CopyTiles`, `UpdateTiles`, `UpdateTileMappings`, `CopyTileMappings`, `ResizeTilePool`, `TiledResourceBarrier`.

**Dependencies**
- D3D11 wrapper classes (`D3D11Buffer`, `D3D11*View`, `D3D11*Shader`, states).
- DXVK backend objects (`DxvkContext`, `DxvkImage/View`, `DxvkBuffer/View`, sparse page tables/binds).
- Vulkan enums/structs and format metadata utilities (`lookupFormatInfo`, `vk::makeSubresourceLayers`, block alignment helpers).

**Integration role**
- Acts as the D3D11 runtime-facing command/state bridge in DXVK:
  - Validates D3D11 call semantics.
  - Maintains API-visible state for `Get*` methods.
  - Emits optimized Vulkan-facing command stream with batching (`BatchDraw*`, indirect multidraw coalescing).
  - Handles context restore/reset boundaries (`ResetCommandListState`, `RestoreCommandListState`).

**Risks / notable edge cases**
- Very high complexity surface: graphics + compute + sparse + hazard rules in one unit; regression risk is high.
- Lazy-binding correctness depends on subtle dirty-mask invariants; issues may appear only with specific shader binding masks.
- Multi-plane/packed-format paths (`CopyImage`, `UpdateImage`, `ClearImageView`) are intricate and easy to break.
- Potential bug pattern in stubs:
  - `SetResourceMinLOD` / `GetResourceMinLOD` use non-static `bool s_errorShown` and conditional shape that likely suppresses intended one-time logging.
- `ClearView` planar-video component mapping logic appears subtle and worth re-checking for per-plane channel indexing correctness.
- Many operations silently return on invalid input (D3D-like no-op behavior), which can hide app or translation mistakes.

**Study notes**
- For debugging render/resource corruption, start with:
  1. hazard resolution (`Resolve*Hazards`, `Test*Hazards`);
  2. copy/update format+alignment checks (`CopyImage`, `UpdateTexture`);
  3. lazy binding transitions (`BindShader`, `ApplyDirty*`).
- For performance analysis, inspect:
  - draw/indirect batching paths,
  - lazy binding fast path,
  - small-buffer direct updates vs staging path.
- For correctness at command list boundaries, inspect paired logic:
  - `ResetCommandListState` vs `RestoreCommandListState`.

