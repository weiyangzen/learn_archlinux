# Research: sources/gaming/dxvk/src/d3d11/d3d11_on_12_interfaces.h

Source group: `group-017800-7e7f02ae5acf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/d3d11/d3d11_main.cpp`
- **Purpose:** Entry-point glue for D3D11 device creation APIs (`D3D11CreateDevice*`, `D3D11CoreCreateDevice`, `D3D11On12CreateDevice`), bridging DXGI/D3D11 calls to DXVK Vulkan objects.
- **Important symbols/config:** `D3D11InternalCreateDevice`, `D3D11InternalCreateDeviceAndSwapChain`, feature-level probing/defaults, `IDXGIDXVKAdapter` fast path, `ID3D12DXVKInteropDevice` import path, global `Logger::s_instance("d3d11.log")`.
- **Dependencies:** DXGI factory/adapter interfaces, `DxvkInstance`/`DxvkAdapter`/`DxvkDevice`, `D3D11DXGIDevice`, D3D12 interop interface methods for Vulkan handles/extensions/queue lock.
- **Integration role:** Central constructor pipeline for all D3D11 and D3D11On12 runtime objects before contexts/swapchains/resources are used.
- **Risks:** Adapter fallback heuristics may pick unintended GPU; strict argument validation can break apps relying on loose behavior; `D3D11On12CreateDevice` supports only one queue and one-bit node mask; failure paths often collapse to `E_FAIL`.
- **Study notes:** Trace this first when debugging init failures or wrong feature level/device selection.

### `sources/gaming/dxvk/src/d3d11/d3d11_on_12.cpp`
- **Purpose:** Implements `ID3D11On12Device` behavior for wrapping D3D12 resources and explicit acquire/release synchronization.
- **Important symbols/config:** `CreateWrappedResource`, `AcquireWrappedResources`, `ReleaseWrappedResources`, `GetD3D12Device`, `D3D11_ON_12_RESOURCE_INFO`.
- **Dependencies:** `ID3D12DXVKInteropDevice` for Vulkan resource/layout mapping, `D3D11Buffer`/`D3D11Texture*` constructors from D3D12-desc conversion, immediate context acquire/release hooks.
- **Integration role:** Runtime bridge for 11-on-12 applications using wrapped resources in mixed D3D11/D3D12 workflows.
- **Risks:** No sparse-heap wrapping support; wrong state/layout assumptions can cause hazards; unsupported dimensions return `E_INVALIDARG`.
- **Study notes:** Pair with `GetResource11on12Info` in resource module to understand wrapped resource metadata flow.

### `sources/gaming/dxvk/src/d3d11/d3d11_on_12.h`
- **Purpose:** Declares DXVK’s 11-on-12 device class and compatibility interface extension for `GetD3D12Device`.
- **Important symbols/config:** `ID3D11On12Device1_DXVK`, `D3D11_ON_12_RESOURCE_INFO`, `D3D11on12Device` members (`m_d3d12Device`, `m_d3d12Queue`).
- **Dependencies:** `d3d11_on_12_interfaces.h`, COM wrappers, D3D12/D3D11 headers.
- **Integration role:** Shared contract for 11-on-12 resource import/wrapping logic used across modules.
- **Risks:** Header compatibility divergence is explicitly managed; downstream code must use the DXVK-specific interface UUID when stock headers lack it.
- **Study notes:** Good reference for what state is persisted per wrapped resource.

### `sources/gaming/dxvk/src/d3d11/d3d11_on_12_interfaces.h`
- **Purpose:** Defines `ID3D12DXVKInteropDevice`, the private D3D12↔Vulkan interop interface consumed by D3D11On12 paths.
- **Important symbols/config:** Methods for DXGI adapter fetch, Vulkan handles/extensions/features/queue info/layout/resource info, queue lock/unlock.
- **Dependencies:** Vulkan loader types, `d3d11on12.h`, COM UUID declarations.
- **Integration role:** Hard dependency boundary between DXVK D3D11 code and vkd3d-proton-style D3D12 device internals.
- **Risks:** ABI mismatch or missing QI support breaks all 11-on-12 creation/wrapping.
- **Study notes:** Treat as an interop ABI contract; changes require coordinated producer/consumer updates.

### `sources/gaming/dxvk/src/d3d11/d3d11_options.cpp`
- **Purpose:** Parses runtime config/environment into `D3D11Options`.
- **Important symbols/config:** Option keys (`d3d11.*`, `dxgi.*`), LOD bias clamp `[-2.0, 1.0]`, `cachedDynamicResources` flag parsing, `DXVK_SHADER_DUMP_PATH`.
- **Dependencies:** `Config`, `fclamp`, env helpers, optional `dxgitrace.dll` detection.
- **Integration role:** Central policy object affecting shader sampling, barriers, mapping behavior, frame latency, command stream determinism.
- **Risks:** Misconfig can trade correctness for performance (`relaxed*`, forced barriers, direct mapping disable); unknown cache flags only warn.
- **Study notes:** Cross-check with sampler/texture/swapchain code to see actual option consumption.

### `sources/gaming/dxvk/src/d3d11/d3d11_options.h`
- **Purpose:** Declares all D3D11/DXGI runtime-tunable options with intent comments.
- **Important symbols/config:** Fields like `forceCompute*Barriers`, `sampler*`, `maxFrameLatency`, `cachedDynamicResources`, `reproducibleCommandStream`, `disableDirectImageMapping`.
- **Dependencies:** Config and core DXVK/DXGI include types.
- **Integration role:** Shared configuration schema consumed by device/context/resource creation logic.
- **Risks:** Several options intentionally allow non-default semantics/perf tradeoffs.
- **Study notes:** Use comments here as authoritative semantics baseline before tracing implementation.

### `sources/gaming/dxvk/src/d3d11/d3d11_query.cpp`
- **Purpose:** Implements D3D11 query/predicate/event objects on top of Vulkan queries/events.
- **Important symbols/config:** `D3D11Query` constructor query-type mapping, `Begin/End`, `DoBegin/DoEnd` state machine, `GetData`, `m_resetCtr`, stall tracking.
- **Dependencies:** `DxvkQuery`, `DxvkEvent`, immediate context behavior, D3D10 compatibility wrapper, destruction notifier.
- **Integration role:** Provides occlusion/timestamp/pipeline/SO stats and predicate compatibility for higher-level command submission.
- **Risks:** Query semantics differ subtly (noted SO overflow stream mapping FIXME); incorrect begin/end sequence handled permissively; timestamp disjoint logic depends on two writes and comparison.
- **Study notes:** For query bugs, inspect `m_state` transitions plus `m_resetCtr` synchronization first.

### `sources/gaming/dxvk/src/d3d11/d3d11_query.h`
- **Purpose:** Declares query object API, state, and helper predicates.
- **Important symbols/config:** `D3D11_VK_QUERY_STATE`, `MaxGpuQueries=2`, `IsScoped`, `TrackStalls`, `NotifyStall`, `ValidateDesc`, `AsPredicate`.
- **Dependencies:** DXVK GPU query/event objects, D3D10 query shim.
- **Integration role:** Defines per-query lifecycle and compatibility surface used by context methods.
- **Risks:** State and atomics are critical for correctness under deferred/immediate context interactions.
- **Study notes:** Keep this open while reading `GetData` and context command emission paths.

### `sources/gaming/dxvk/src/d3d11/d3d11_rasterizer.cpp`
- **Purpose:** Builds Vulkan rasterizer state from D3D11 rasterizer descriptors and exposes COM interfaces.
- **Important symbols/config:** Fill/cull/front-face mapping, depth bias storage, conservative raster decode, line rasterization mode selection via device features, `NormalizeDesc`.
- **Dependencies:** `DxvkRasterizerState`, feature flags (`extLineRasterization`), D3D10 wrapper.
- **Integration role:** State-object creation path feeding pipeline state compilation/binding.
- **Risks:** Invalid desc rejection can be app-visible; line mode behavior depends on extension support; forced sample count validated via utility.
- **Study notes:** Compare normalized descriptors with state hashing rules to understand dedup behavior.

### `sources/gaming/dxvk/src/d3d11/d3d11_rasterizer.h`
- **Purpose:** Declares rasterizer state object class and descriptor promotion/normalization helpers.
- **Important symbols/config:** `DescType=D3D11_RASTERIZER_DESC2`, `PromoteDesc` overloads, `GetState`, `GetDepthBias`.
- **Dependencies:** State-object set template, D3D10 rasterizer interface.
- **Integration role:** Type contract for device-side rasterizer cache (`D3D11StateObjectSet`).
- **Risks:** Promotion defaults (`ForcedSampleCount=0`, conservative raster off) influence legacy API behavior.
- **Study notes:** Useful when reconciling `CreateRasterizerState`/`CreateRasterizerState1/2` differences.

### `sources/gaming/dxvk/src/d3d11/d3d11_resource.cpp`
- **Purpose:** Implements DXGI wrappers around D3D11 resources (`IDXGIResource1`, `IDXGIKeyedMutex`) and common resource utility functions.
- **Important symbols/config:** `D3D11DXGIKeyedMutex::AcquireSync/ReleaseSync`, `D3D11DXGIResource::GetSharedHandle/CreateSharedHandle/CreateSubresourceSurface`, `GetResource11on12Info`, `GetCommonResourceDesc`, private ref helpers.
- **Dependencies:** Texture/buffer common helpers, keyed mutex support, Win32/KMT sharing utilities, immediate context synchronization.
- **Integration role:** Interop layer for resource sharing, keyed synchronization, DXGI metadata, and internal typed-resource utility dispatch.
- **Risks:** Fallback behavior can silently degrade (`S_OK` on unsupported legacy paths); threading warning on `ReleaseSync` without context lock; handle types/misc flags are strict.
- **Study notes:** Critical for cross-process/resource-sharing bug triage and 11-on-12 metadata retrieval.

### `sources/gaming/dxvk/src/d3d11/d3d11_resource.h`
- **Purpose:** Declares DXGI resource/keyed-mutex wrappers, helper functions, and `D3D11ResourceRef` RAII typed private-reference holder.
- **Important symbols/config:** `D3D11_COMMON_RESOURCE_DESC`, helper APIs (`GetCommonResourceDesc`, `CheckResourceViewCompatibility`, `ResourceAddRefPrivate`), `D3D11ResourceRef` move/copy semantics.
- **Dependencies:** D3D11 interfaces, texture/buffer private ref methods, 11-on-12 resource info type.
- **Integration role:** Shared utility header heavily reused by views/context/resource tracking.
- **Risks:** Incorrect typed private ref handling would cause lifetime bugs; helpers assume resource RTTI via `GetType`.
- **Study notes:** `D3D11ResourceRef` is a key building block for safe internal resource ownership.

### `sources/gaming/dxvk/src/d3d11/d3d11_sampler.cpp`
- **Purpose:** Converts D3D11 sampler descriptors to `DxvkSamplerKey`, applies option-based overrides, and creates Vulkan samplers.
- **Important symbols/config:** Bit-level `D3D11_FILTER` decoding, option-driven LOD bias/anisotropy overrides, address/compare/reduction decode, `NormalizeDesc`.
- **Dependencies:** `d3d11_util` decode helpers, `D3D11Options`, DXVK sampler creation.
- **Integration role:** State object for texture sampling semantics used in shader resource binding.
- **Risks:** Descriptor normalization mutates fields (anisotropy/compare/border reset); unsupported filters fail `E_INVALIDARG`; global overrides may affect visual fidelity.
- **Study notes:** For texture-quality issues, inspect device options plus sampler normalization path together.

### `sources/gaming/dxvk/src/d3d11/d3d11_sampler.h`
- **Purpose:** Declares sampler state object with descriptor access, Vulkan sampler handle retrieval, and validation helpers.
- **Important symbols/config:** `DescType=D3D11_SAMPLER_DESC`, `GetDXVKSampler`, static `NormalizeDesc`.
- **Dependencies:** State object set and D3D10 sampler wrapper.
- **Integration role:** Type used by state-object cache and pipeline binding code.
- **Risks:** Validation boundaries here enforce API correctness at create time.
- **Study notes:** Keep alongside state hashing for understanding sampler deduplication.

### `sources/gaming/dxvk/src/d3d11/d3d11_shader.cpp`
- **Purpose:** Handles DXBC→IR/SPIR-V conversion, shader module caching, interface/class metadata extraction, and ICB lowering support.
- **Important symbols/config:** `D3D11ShaderConverter`, converter options (`boundCheckShaderIo`, `lowerIcb`, tess factor limit), pass-through GS creation, `D3D11CommonShader::CreateIrShader`, `D3D11ShaderModuleSet`.
- **Dependencies:** `dxbc_spv` parser/converter, `DxvkDevice` shader cache APIs, class linkage system, buffer creation for large immediate constants.
- **Integration role:** Core shader compilation/cache path behind all D3D11 shader object creation.
- **Risks:** Converter failures surface as `E_INVALIDARG`; concurrent compile race handled but still compiles duplicate work transiently; ICB lowering path depends on compile flags and size threshold.
- **Study notes:** Start here for shader compilation crashes, missing reflection/class linkage, or cache misses.

### `sources/gaming/dxvk/src/d3d11/d3d11_shader.h`
- **Purpose:** Declares shader-stage mapping, resource-binding index layout, common shader container, templated D3D11 shader COM wrappers, and module-set cache.
- **Important symbols/config:** `GetShaderStage`, `D3D11ShaderResourceMapping` constants and index math, `D3D11CommonShader`, `D3D11ShaderModuleSet`.
- **Dependencies:** DXVK shader/IR types, D3D10 shader compatibility wrappers, linkage/util interfaces.
- **Integration role:** Canonical binding-space contract across shader conversion, pipeline layout, and runtime binding code.
- **Risks:** Any mismatch in binding index math causes systemic resource binding bugs.
- **Study notes:** Memorize `compute*Binding` layout; it is foundational for debugging descriptor-set mismatches.

### `sources/gaming/dxvk/src/d3d11/d3d11_state.cpp`
- **Purpose:** Implements hash/equality functions for D3D11 state descriptors used in unique-object caches.
- **Important symbols/config:** `D3D11StateDescHash` and `D3D11StateDescEqual` overloads, special-case handling when independent blend disabled.
- **Dependencies:** `DxvkHashState`, descriptor structs from D3D11 headers.
- **Integration role:** Enables deduplicated state object creation with stable key semantics.
- **Risks:** Float equality/hash behavior can be sensitive to NaNs/uninitialized fields; blend target truncation logic must match runtime expectations.
- **Study notes:** Essential when diagnosing duplicated state objects or missed cache hits.

### `sources/gaming/dxvk/src/d3d11/d3d11_state.h`
- **Purpose:** Declares descriptor hash/equality functors and generic `D3D11StateObjectSet` cache/lifecycle manager.
- **Important symbols/config:** `Create` (lookup or allocate), `Destroy` with version guard and re-entrancy-safe removal.
- **Dependencies:** Mutex, unordered_map, state hash/equality functors, state object interface contract (`Desc`, `IsCurrent`).
- **Integration role:** Shared infrastructure for sampler/rasterizer/blend/depth-stencil object uniquing.
- **Risks:** Lifetime correctness depends on version checks and notifier callbacks; map key stability is critical.
- **Study notes:** Read with specific state classes to understand ownership and destruction semantics.

### `sources/gaming/dxvk/src/d3d11/d3d11_state_object.cpp`
- **Purpose:** Minimal implementation of `ID3DDeviceContextState` wrapper object with COM QI and destruction notifier support.
- **Important symbols/config:** `D3D11DeviceContextState::QueryInterface`.
- **Dependencies:** Device-child base class, notifier.
- **Integration role:** Opaque container for captured/restorable context state blocks.
- **Risks:** Limited scope by design (does not emulate full interface-disabling behavior noted in header comment).
- **Study notes:** Low complexity; focus on where `SetState`/`GetState` are invoked elsewhere.

### `sources/gaming/dxvk/src/d3d11/d3d11_state_object.h`
- **Purpose:** Declares `D3D11DeviceContextState` including stored `D3D11ContextState`.
- **Important symbols/config:** `SetState`, `GetState`, comment documenting partial D3D11 behavior implementation.
- **Dependencies:** Device, context-state struct, device-child base.
- **Integration role:** ABI object handed to apps for state block functionality.
- **Risks:** Apps expecting full Microsoft emulation of disabled interfaces may see differences.
- **Study notes:** Treat as an opaque snapshot holder in DXVK’s implementation.

### `sources/gaming/dxvk/src/d3d11/d3d11_swapchain.cpp`
- **Purpose:** Implements DXGI Vulkan swapchain wrapper: presentation flow, back-buffer management, frame latency semaphore behavior, colorspace/HDR/gamma handling, HUD/latency integration.
- **Important symbols/config:** `Present`/`PresentImage`, `CreatePresenter`, `CreateBackBuffers`, `SyncFrameLatency`, `SetFrameLatency`, `SetColorSpace`, `SetHDRMetaData`, `GetSurfaceFormat`.
- **Dependencies:** Immediate context flush/CS submission, `Presenter`, `DxvkSwapchainBlitter`, latency tracker/reflex device, Win32 handle/semaphore APIs.
- **Integration role:** Final presentation and pacing boundary between D3D11 rendering and Vulkan WSI.
- **Risks:** Incorrect frame-latency signaling can deadlock apps; occlusion/reset paths must still release sync; colorspace/format mismatch handling is sensitive; `SetPresentRegion` unimplemented.
- **Study notes:** This is the primary file for frame pacing, present stalls, and HDR/colorspace issues.

### `sources/gaming/dxvk/src/d3d11/d3d11_swapchain.h`
- **Purpose:** Declares `D3D11SwapChain` COM interface and internal presentation helper methods/state.
- **Important symbols/config:** back-buffer list, frame-id/latency fields, `m_frameLatencyEvent`, `m_colorSpace`, private creation/destroy/sync helpers.
- **Dependencies:** texture wrappers, HUD, latency and blitter systems, sync callback fence.
- **Integration role:** Structural contract for swapchain runtime state.
- **Risks:** Multi-component lifecycle ordering (presenter, back buffers, latency tracker, handles) must stay consistent.
- **Study notes:** Use as a map before stepping through `PresentImage` call chain.

### `sources/gaming/dxvk/src/d3d11/d3d11_texture.cpp`
- **Purpose:** Core texture implementation covering image creation/import/sharing, map-mode strategy, view compatibility, subresource layout, DXGI/GDI/Vulkan interop wrappers, and concrete texture1D/2D/3D COM objects.
- **Important symbols/config:** `D3D11CommonTexture` ctor, `DetermineMapMode`, `NormalizeTextureProperties`, `CheckViewCompatibility`, `ExportImageInfo`, `CreateMappedBuffer`, `D3D11DXGISurface`, `D3D11VkInteropSurface`, `GetCommonTexture`.
- **Dependencies:** DXVK image/buffer APIs, format lookup/family, shared-resource Win32/KMT helpers, device options (`disableMsaa`, `disableDirectImageMapping`, `cachedDynamicResources`), 11-on-12 import info.
- **Integration role:** Resource backbone for almost all D3D11 texture operations and interop scenarios.
- **Risks:** Very high complexity area; sharing flags/feature-level validation strict; map-mode heuristics affect performance/correctness; linear vs optimal tiling and layout choices can expose driver edge cases.
- **Study notes:** Prioritize understanding map modes and sharing/import paths; many higher-level bugs originate here.

### `sources/gaming/dxvk/src/d3d11/d3d11_texture.h`
- **Purpose:** Declares common texture abstractions, map/subresource bookkeeping, DXGI surface/interop classes, and concrete texture COM wrappers.
- **Important symbols/config:** `D3D11_COMMON_TEXTURE_MAP_MODE`, `D3D11_COMMON_TEXTURE_DESC`, dirty-region tracking APIs, sequence tracking, `D3D11Texture1D/2D/3D`, `GetCommonTexture`.
- **Dependencies:** DXVK CS/device/resource types, D3D10 wrappers, 11-on-12/resource headers.
- **Integration role:** Central type contract tying context mapping/copy code to concrete texture objects.
- **Risks:** Incorrect use of mapping helpers (notify/unmap/dirty regions/sequence) can cause stale data or unnecessary sync.
- **Study notes:** Keep handy when reading context `Map/Unmap`, `UpdateSubresource`, and view creation code.

### `sources/gaming/dxvk/src/d3d11/d3d11_util.cpp`
- **Purpose:** Utility conversions and feature-flag derivations between D3D11 and Vulkan concepts.
- **Important symbols/config:** `DecodeSampleCount`, `DecodeAddressMode`, `DecodeCompareOp`, `DecodeReductionMode`, `DecodeConservativeRasterizationMode`, `Get*FormatFeatures`, `GetPackedDepthStencilFormat`, `IsMinMaxFilter`.
- **Dependencies:** Vulkan enums, D3D11 enums, logger.
- **Integration role:** Shared low-level translation helpers used by sampler/rasterizer/texture/view paths.
- **Risks:** Unsupported/invalid enums may log and fall back, potentially masking app issues if callers do not pre-validate.
- **Study notes:** Good sanity-check point for enum mapping regressions.

### `sources/gaming/dxvk/src/d3d11/d3d11_util.h`
- **Purpose:** Declares utility functions and `D3D11BindingMask` helper for sparse binding tracking/compaction.
- **Important symbols/config:** `D3D11BindingMask` bitfields and setters, `CompactSparseList`, declarations of decode/feature helpers.
- **Dependencies:** DXVK device/types, bit utilities, D3D11 includes.
- **Integration role:** Shared utility header used across shader binding and resource/view validation paths.
- **Risks:** Binding mask index bounds are caller-enforced; misuse can corrupt binding compaction behavior.
- **Study notes:** `D3D11BindingMask` intersects with shader module metadata and runtime state filtering.

