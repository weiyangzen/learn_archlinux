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
