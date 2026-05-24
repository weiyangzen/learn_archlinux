# Research: sources/graphics/mesa/src/gallium/frontends/d3d10umd/InputAssembly.cpp

Source group: `group-021176-c77d79592bc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Adapter.cpp`
- **Purpose:** D3D10 UMD adapter entrypoints (`OpenAdapter10`, `OpenAdapter10_2`, `CloseAdapter`) and adapter-level capability/version plumbing.
- **Important symbols/config:** `OpenAdapterCommon`, `SupportedDDIInterfaceVersions[]`, `numAdapters`, interface-version switches gated by `SUPPORT_D3D10_1` / `SUPPORT_D3D11`.
- **Dependencies:** `Device.h` (`CalcPrivateDeviceSize`, `CreateDevice`), `State.h` (`Adapter` casts), Gallium `pipe_screen` via `d3d10_create_screen()`.
- **Integration role:** First handshake with D3D runtime; installs adapter function tables and creates the Gallium screen object used by all devices.
- **Risks:** Minimal validation in `GetCaps` (zero-fills any cap query), unsupported interface returns coarse `E_FAIL`; global `numAdapters` not synchronized.
- **Study notes:** Track adapter lifecycle together with `Device.cpp` to understand ownership (`screen->destroy` in `CloseAdapter`).

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/D3DKMT.cpp`
- **Purpose:** User-mode stubs for D3DKMT kernel thunks so this DLL can load as software driver.
- **Important symbols/config:** Many exports return `STATUS_NOT_IMPLEMENTED`; limited successful paths (`D3DKMTCreateDevice`, adapter-open helpers, select `QueryAdapterInfo`, `GetDeviceState`).
- **Dependencies:** Windows D3DKMT types/APIs (`GetModuleHandleEx`, `GetModuleFileNameW`), debug logging macros.
- **Integration role:** Satisfies runtime expectations for thunk exports without real KMD interaction.
- **Risks:** Large unsupported surface area may break apps/features expecting real KMT behavior; several functions return hardcoded handles/LUIDs.
- **Study notes:** Key compatibility point is `D3DKMTQueryAdapterInfo` cases (UMD filename, segment sizes, driver version).

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Debug.cpp`
- **Purpose:** Debug output, HRESULT diagnostics, assertion trap behavior.
- **Important symbols/config:** `st_debug` flags parsed from `ST_DEBUG`; `DebugPrintf`, `CheckHResult`, `AssertFail`.
- **Dependencies:** `util/u_debug.h` flag parsing; Win32 debug APIs (`OutputDebugStringA`, `FormatMessageA`).
- **Integration role:** Common logging/assert utility used across all frontend modules.
- **Risks:** `CheckHResult` assumes `FormatMessageA` succeeds; possible null message formatting edge-case.
- **Study notes:** `MESA_DEBUG` controls runtime debug flag parsing and assert intensity.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Debug.h`
- **Purpose:** Central debug macros/functions and debug feature flags.
- **Important symbols/config:** `ST_DEBUG_*` bits, `ASSERT`, `CHECK_HRESULT`, `LOG_ENTRYPOINT`, `LOG_UNSUPPORTED_ENTRYPOINT`.
- **Dependencies:** `windows.h`, `util/u_debug.h`; MinGW compatibility preprocessor guards.
- **Integration role:** Shared instrumentation layer; controls verbosity and lightweight unsupported-path telemetry.
- **Risks:** `LOG_ENTRYPOINT` compiled out by default (`#if 0`), reducing traceability unless toggled.
- **Study notes:** `ASSERT` behavior differs by build type; important when reading crash paths.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Device.cpp`
- **Purpose:** Device creation/destruction and installation of the full D3D10/DDI + DXGI function tables.
- **Important symbols/config:** `CreateDevice`, `DestroyDevice`, `Flush`, `CheckFormatSupport`, `CheckMultisampleQualityLevels`, `DXGI_STATUS_NO_REDIRECTION`.
- **Dependencies:** Nearly every stage module (`Draw`, `InputAssembly`, `OutputMerger`, `Query`, `Rasterizer`, `Resource`, `Shader`, `DxgiFns`), CSO/Gallium APIs.
- **Integration role:** Core dispatcher wiring runtime callbacks to frontend implementations; owns per-device Gallium context and default shaders.
- **Risks:** `CreateDevice` lacks explicit null checks for `context_create`/`cso_create_context` failures; MSAA quality is effectively disabled.
- **Study notes:** Read this first to map callback names to implementation files.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Device.h`
- **Purpose:** Public declarations for device sizing/creation entrypoints.
- **Important symbols/config:** `CalcPrivateDeviceSize`, `CreateDevice`.
- **Dependencies:** `DriverIncludes.h` for DDI types.
- **Integration role:** Adapter layer includes this to register device callbacks.
- **Risks:** None significant; thin header.
- **Study notes:** Use with `Device.cpp` for lifecycle overview.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Draw.cpp`
- **Purpose:** Implements draw calls (indexed/non-indexed/instanced/auto) plus pre-draw state reconciliation.
- **Important symbols/config:** `ResolveState`, `update_velems`, `create_null_index_buffer`, `ClampedUAdd`.
- **Dependencies:** `State.h` device state, `ShaderFindOutputMapping`, Gallium `util_draw_*` and `draw_vbo`.
- **Integration role:** Final execution path from IA/shader state to Gallium draw submissions.
- **Risks:** Allocates synthetic index buffer when none bound (compatibility hack, overhead); asserts on primitive validity.
- **Study notes:** `ResolveState` is critical for stream-output remapping with empty GS cases.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Draw.h`
- **Purpose:** Draw entrypoint declarations.
- **Important symbols/config:** `Draw`, `DrawIndexed`, `DrawInstanced`, `DrawIndexedInstanced`, `DrawAuto`.
- **Dependencies:** D3D10 DDI types via `DriverIncludes.h`.
- **Integration role:** Referenced in `Device.cpp` callback table setup.
- **Risks:** None.
- **Study notes:** Signature mapping mirrors D3D10 DDI dispatch table.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/DriverIncludes.h`
- **Purpose:** Consolidated include layer for DDI build environment.
- **Important symbols/config:** `D3D10DDI_MINOR_HEADER_VERSION 2`; include-order workaround (`d3d10_1.h` before `d3d10umddi.h`).
- **Dependencies:** `winddk_compat.h`, Mesa util inlines/debug.
- **Integration role:** Single compatibility shim used by all frontend files.
- **Risks:** Header/version assumptions may drift with SDK changes.
- **Study notes:** Comment explains real linker issue avoided by include order.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/DxgiFns.cpp`
- **Purpose:** DXGI DDI function implementations (`Present`, gamma caps, residency, resource identity rotation, etc.).
- **Important symbols/config:** `_Present`, `_RotateResourceIdentities`, `_QueryResourceResidency`.
- **Dependencies:** `State.h` casts, `Format.h`, Gallium resource copy and frontbuffer flush.
- **Integration role:** Hooks assigned in `CreateDevice` to satisfy DXGI runtime operations.
- **Risks:** `_SetDisplayMode` and `_Blt` are stubbed; rotation uses full copies (functional but inefficient).
- **Study notes:** `_Present` directly flushes frontbuffer through Gallium screen callback.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/DxgiFns.h`
- **Purpose:** DXGI callback declarations.
- **Important symbols/config:** `_Present`, `_GetGammaCaps`, `_SetDisplayMode`, `_SetResourcePriority`, `_QueryResourceResidency`, `_RotateResourceIdentities`, `_Blt`.
- **Dependencies:** `DriverIncludes.h`.
- **Integration role:** Included by `Device.cpp` for callback table wiring.
- **Risks:** None.
- **Study notes:** Naming with leading underscore distinguishes DXGI wrappers from D3D10 DDI callbacks.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Format.cpp`
- **Purpose:** DXGI-to-Gallium format translation and DXGI enum name lookup.
- **Important symbols/config:** `FormatTranslate`, `FormatToName`, `HAVE_SRGB`.
- **Dependencies:** `State.h`, pipe format enums, debug logging.
- **Integration role:** Shared converter used by resource/view creation and format capability checks.
- **Risks:** Unsupported formats fall back to `PIPE_FORMAT_NONE`; typeless mappings are approximations that may not preserve exact semantics.
- **Study notes:** Depth-sensitive translation depends on `depth` boolean for typeless depth/stencil cases.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Format.h`
- **Purpose:** Format utility API declarations.
- **Important symbols/config:** `FormatTranslate`, `FormatToName`.
- **Dependencies:** `DriverIncludes.h`.
- **Integration role:** Imported broadly across IA/resource/output/shader modules.
- **Risks:** None.
- **Study notes:** Central for tracing format-related behavior.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/InputAssembly.cpp`
- **Purpose:** IA stage state: topology, vertex/index buffers, input layouts.
- **Important symbols/config:** `IaSetTopology`, `IaSetVertexBuffers`, `IaSetIndexBuffer`, `CreateElementLayout`.
- **Dependencies:** `FormatTranslate`, `State.h` structures (`ElementLayout`, `Device`).
- **Integration role:** Prepares vertex fetch/indexing state consumed by draw paths.
- **Risks:** Gapped input registers only logged (`"gap"`); assumes certain formats for index buffers.
- **Study notes:** `draw_so_target` tracking ties IA buffer binding to DrawAuto stream-output behavior.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/InputAssembly.h`
- **Purpose:** IA function declarations.
- **Important symbols/config:** layout sizing/creation/destruction plus IA setters.
- **Dependencies:** `DriverIncludes.h`.
- **Integration role:** Used by `Device.cpp` callback assignment.
- **Risks:** None.
- **Study notes:** Good quick map of IA API coverage.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/OutputMerger.cpp`
- **Purpose:** OM stage resources/states: RT/DS views, clears, blend/depth-stencil state, framebuffer binding.
- **Important symbols/config:** `CreateRenderTargetView`, `ClearRenderTargetView`, `SetRenderTargets`, `CreateBlendState(1)`, `CreateDepthStencilState`.
- **Dependencies:** `FormatTranslate`, Gallium framebuffer/format utilities.
- **Integration role:** Bridges D3D10 OM semantics to Gallium surfaces and pipeline states.
- **Risks:** Buffer RTV unsupported; integer clear conversion has custom clamp logic (sensitive edge behavior).
- **Study notes:** `SetRenderTargets` computes framebuffer min size and applies full pipe framebuffer state.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/OutputMerger.h`
- **Purpose:** OM API declarations (view/state create/destroy/set/clear).
- **Important symbols/config:** Blend v1 and v1.1 entrypoints (`CreateBlendState`/`CreateBlendState1`).
- **Dependencies:** `DriverIncludes.h`.
- **Integration role:** Callback source for device function table.
- **Risks:** None.
- **Study notes:** Header mirrors major OM DDI surface/state categories.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Query.cpp`
- **Purpose:** Query object lifecycle, begin/end/getdata, predication, and counter capability stubs.
- **Important symbols/config:** `TranslateQueryType`, `QueryGetData`, `SetPredication`, `CheckPredicate`.
- **Dependencies:** `State.h`, Gallium query APIs, DXGI error signaling.
- **Integration role:** Synchronization/visibility path for occlusion/timestamp/pipeline stats and conditional rendering.
- **Risks:** `wait` derivation in `QueryGetData` from `D3D10_DDI_GET_DATA_DO_NOT_FLUSH` is subtle and easy to mis-handle; unsupported counters always error.
- **Study notes:** Sequence-number tracking exists specifically for `wgfasync` ordering expectations.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Query.h`
- **Purpose:** Query/predication declarations.
- **Important symbols/config:** `CheckPredicate(Device*)` helper used by copy/update ops.
- **Dependencies:** Forward-declared `Device`, DDI types.
- **Integration role:** Shared between query management and command paths that must honor predication.
- **Risks:** Minor typo: duplicated `APIENTRY` in `DestroyQuery` declaration.
- **Study notes:** Identify all call sites of `CheckPredicate` to understand conditional execution coverage.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/README.md`
- **Purpose:** High-level status note for this frontend.
- **Important symbols/config:** States tracker is D3D10 UMD DDI; uses TGSI (not NIR); SW rasterizers only.
- **Dependencies:** Refers to target-level README for deployment details.
- **Integration role:** Scope boundary for expected capabilities/perf.
- **Risks:** Feature limitations are intentional but broad (software-only, legacy IR).
- **Study notes:** Use as context when evaluating unsupported/stubbed paths in code.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Rasterizer.cpp`
- **Purpose:** Viewport/scissor setup and rasterizer state creation/binding.
- **Important symbols/config:** `SetViewports`, `SetScissorRects`, `CreateRasterizerState`, translate helpers for cull/fill.
- **Dependencies:** `State.h`, Gallium rasterizer/scissor/viewport state APIs.
- **Integration role:** Maps D3D raster rules to Gallium rasterizer state and dynamic viewport/scissor state.
- **Risks:** Multisample hard-disabled (`state.multisample = 0`), possible behavior gaps versus D3D settings.
- **Study notes:** Coordinates conversion in `SetViewports` uses D3D-to-Gallium Y inversion.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Rasterizer.h`
- **Purpose:** Rasterizer module API declarations.
- **Important symbols/config:** viewport/scissor setters and rasterizer state lifecycle functions.
- **Dependencies:** `DriverIncludes.h`.
- **Integration role:** Device callback wiring surface.
- **Risks:** None.
- **Study notes:** Pairs directly with `Rasterizer.cpp` implementations.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Resource.cpp`
- **Purpose:** Resource lifecycle, map/unmap, copies, update-from-CPU, compatibility checks.
- **Important symbols/config:** `CreateResource`, `ResourceMap/Unmap`, `ResourceCopy(Region)`, `ResourceUpdateSubResourceUP`, `areResourcesCompatible`.
- **Dependencies:** `FormatTranslate`, `CheckPredicate`, Gallium transfer/copy utilities (`util_copy_rect`, `util_resource_copy_region`).
- **Integration role:** Core memory/data path for buffers/textures across all shader and OM/IA usage.
- **Risks:** Likely bug: after `screen->resource_create`, code checks `if (!pResource)` instead of `if (!pResource->resource)`; shared-resource open path unimplemented; many `assert`-based assumptions.
- **Study notes:** Subresource math (`subResourceBox`) is reused across map/init/update flows; important for mip/array correctness.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Resource.h`
- **Purpose:** Resource API declarations.
- **Important symbols/config:** size/create/open/destroy/map/copy/resolve/update entrypoints.
- **Dependencies:** `DriverIncludes.h`.
- **Integration role:** Referenced heavily by device callback table and other modules.
- **Risks:** None in header itself.
- **Study notes:** Good index of implemented vs stubbed resource features (`OpenResource`, `ResourceResolveSubResource`).

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Shader.cpp`
- **Purpose:** Shader/sampler/SRV creation & binding, stage resource binding, stream-output setup, mipmap generation.
- **Important symbols/config:** `Shader_tgsi_translate`, `Create*Shader`, `Set*ShaderResources/Samplers/ConstantBuffers`, `CreateGeometryShaderWithStreamOutput`, `ShaderFindOutputMapping`.
- **Dependencies:** TGSI/ureg, Gallium shader/sampler/view APIs, `Query::CheckPredicate` for `GenMips`.
- **Integration role:** Central translation layer from D3D shader bytecode/resources to Gallium state objects.
- **Risks:** TGSI-only path limits future compatibility; many assumptions enforced by `assert`; unsupported sampler filter bit (`TEXT_1BIT_FILTER`) only logged.
- **Study notes:** Empty-shader fallback and GS stream-output remap logic are key for robustness with unusual app shader binding patterns.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/Shader.h`
- **Purpose:** Shader module declarations (all shader stages, samplers, SRVs, SO targets, mipgen).
- **Important symbols/config:** `CreateEmptyShader`/`DeleteEmptyShader`, `ShaderFindOutputMapping`, D3D10.1 SRV variants.
- **Dependencies:** `DriverIncludes.h`.
- **Integration role:** Largest callback surface in `CreateDevice`.
- **Risks:** None directly; reflects complexity concentrated in `Shader.cpp`.
- **Study notes:** Use as navigation map for stage-specific handlers.

## `sources/graphics/mesa/src/gallium/frontends/d3d10umd/ShaderDump.cpp`
- **Purpose:** Minimal shader dump utilities (raw DWORD stream printing).
- **Important symbols/config:** `dx10_shader_dump_binary`, `dx10_shader_dump_tokens`.
- **Dependencies:** `util/u_debug.h` for `debug_printf`.
- **Integration role:** Auxiliary diagnostics for shader debugging.
- **Risks:** No real disassembly (TODO noted), so debugging is low-level hex only.
- **Study notes:** Useful when verifying input shader blob lengths (`code[1]` token count).

