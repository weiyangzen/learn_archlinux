# Research: sources/gaming/dxvk/src/d3d9/d3d9_fixed_function.cpp

Source group: `group-017805-7faea71deea7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_fixed_function.cpp`
- **Purpose:** Generates and/or selects fixed-function D3D9 VS/PS behavior as SPIR-V (fog, alpha test, lighting, texenv pipeline, point sprites, clip planes), plus ubershader module wiring.
- **Important symbols/config:** `DoFixedFunctionFog`, `DoFixedFunctionAlphaTest`, `SetupRenderStateBlock`, `SetupSpecUBO`, `D3D9FFShaderCompiler`, `D3D9FFShader`, `D3D9FFShaderModuleSet`, `D3D9FFShaderKey*`; spec constants (`Spec*`) drive many runtime branches.
- **Dependencies:** Heavy use of `SpirvModule`, `D3D9ShaderSpecConstantManager`, `DxvkBindingInfo`, `D3D9ShaderResourceMapping`, push constants (`D3D9RenderStateInfo`), precompiled blobs (`d3d9_fixed_function_vert/frag/...`).
- **Integration role:** Core bridge from D3D9 fixed-function state to Vulkan shaders; feeds shader cache via key hashing and registers generated shaders on `DxvkDevice`.
- **Risks:** Very branch-heavy shader generation; correctness sensitive for legacy quirks (fog modes, texcoord transform/projected logic, bump env, alpha precision). Potential maintainability risk from massive monolithic compile paths and subtle D3D9 compatibility assumptions.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_fixed_function.h`
- **Purpose:** Public declarations for fixed-function shader helpers, shader wrappers, shader key hashing/equality, and module cache container.
- **Important symbols/config:** `D3D9FogContext`, `D3D9AlphaTestContext`, `D3D9FixedFunctionOptions`, `GetGlobalSamplerSetIndex()`, `GetPushSamplerOffset()`, `D3D9FFShader`, `D3D9FFShaderModuleSet`.
- **Dependencies:** Pulls in caps/state/shader-analysis and DXVK shader/binding types; shared by compiler/use sites.
- **Integration role:** Contracts between D3D9 device/state code and fixed-function shader subsystem.
- **Risks:** Push/sampler offset constants must stay ABI-consistent with render-state layout and descriptor bindings.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_format.cpp`
- **Purpose:** Maps D3D9 formats to Vulkan formats/swizzles/conversion requirements and applies vendor/options-based support policy.
- **Important symbols/config:** `ConvertFormatUnfixed`, `GetFormatAlignedBlockSize`, `D3D9VkFormatTable::{GetFormatMapping,GetUnsupportedFormatInfo,RefreshFormatSupport}`.
- **Dependencies:** `D3D9Adapter`, `DxvkAdapter` feature queries, `D3D9Options`, vendor detection.
- **Integration role:** Central format capability and fallback logic used by resource creation/validation/caps.
- **Risks:** Large switch table is error-prone; wrong swizzle/conversion selection can silently corrupt texture/depth behavior; vendor-option gates can diverge from real hardware behavior.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_format.h`
- **Purpose:** Defines D3D9 format enum extensions, conversion metadata structs, mapping structs, and helper predicates.
- **Important symbols/config:** `enum class D3D9Format`, `D3D9ConversionFormat`, `D3D9_VK_FORMAT_MAPPING`, `D3D9VkFormatTable`, helpers (`IsFourCCFormat`, `IsDepthFormat`, etc.).
- **Dependencies:** Vulkan format types and DXVK format info/types.
- **Integration role:** Shared type system for all D3D9 format negotiation and interop logic.
- **Risks:** Enum includes unofficial/vendor FOURCCs; any mismatch with runtime mapping table can cause invalid format acceptance/rejection.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_format_helpers.cpp`
- **Purpose:** Executes compute-shader-based buffer→image format conversion for non-native/packed formats.
- **Important symbols/config:** `D3D9FormatHelper::ConvertFormat`, `ConvertGenericFormat`, `InitPipelines`, `CreatePipelineLayout`, `CreatePipeline`; conversion shader blobs (`d3d9_convert_*`).
- **Dependencies:** `DxvkCommandList`, `DxvkImage/BufferView`, descriptor writes, compute pipelines, specialization constants.
- **Integration role:** Runtime conversion path backing `D3D9ConversionFormat_*` cases from format mapping.
- **Risks:** Dispatch extent/macro-pixel math and barriers must be exact; incorrect conversion or synchronization causes visible artifacts/data hazards.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_format_helpers.h`
- **Purpose:** Interface for conversion helper lifecycle and conversion API.
- **Important symbols/config:** `D3D9FormatHelper`, `ConvertFormat`, `ConvertGenericFormat`, `BindingIds`, `m_pipelines[D3D9ConversionFormat_Count]`.
- **Dependencies:** D3D9 format metadata and DXVK device/context.
- **Integration role:** Encapsulates conversion pipeline setup and invocation for D3D9 resource upload paths.
- **Risks:** Pipeline array indexed by enum must stay aligned with `D3D9ConversionFormat`.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_hud.cpp`
- **Purpose:** Implements D3D9-specific HUD items: memory usage, fixed-function shader counts, SWVP/HWVP state.
- **Important symbols/config:** `HudTextureMemory`, `HudFixedFunctionShaders`, `HudSWVPState`; `UpdateInterval` for memory text refresh.
- **Dependencies:** `D3D9DeviceEx`, allocator stats, fixed-function module counters, HUD renderer.
- **Integration role:** Diagnostic visibility for runtime behavior and shader cache growth.
- **Risks:** Low functional risk; displayed counters rely on periodic max aggregation (not instantaneous values).

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_hud.h`
- **Purpose:** Declares D3D9 HUD item classes and render/update interfaces.
- **Important symbols/config:** `HudTextureMemory::UpdateInterval`, `HudFixedFunctionShaders`, `HudSWVPState`.
- **Dependencies:** D3D9 device and shared DXVK HUD interfaces.
- **Integration role:** Plug-in HUD modules for D3D9 backend.
- **Risks:** None major; correctness tied to data providers in `D3D9DeviceEx`.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_include.h`
- **Purpose:** D3D9 common include hub plus platform compatibility shims and D3D9On12 declarations.
- **Important symbols/config:** `DLLEXPORT`, `_WIN32_WINNT` override, missing typedefs, `D3DPOOL_MANAGED_EX`, `D3D9ON12_ARGS`, exported `Direct3DCreate9On12*`, `IDirect3DDevice9On12`, `enum class D3D9ShaderType`.
- **Dependencies:** Windows/D3D9/D3D12 headers and DXVK utility infrastructure.
- **Integration role:** Foundational ABI/interop definitions used across the D3D9 module.
- **Risks:** Platform-conditional macros can affect ABI/build behavior; include-order sensitivity.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_initializer.cpp`
- **Purpose:** Initializes buffers/textures (zero-fill or upload) and schedules GPU init commands with throttled CS submission.
- **Important symbols/config:** `InitBuffer`, `InitTexture`, `InitDeviceLocal*`, `InitHostVisible*`, `ThrottleAllocationLocked`, `ExecuteFlush*`, `SyncSharedTexture`.
- **Dependencies:** `D3D9DeviceEx`, `DxvkContext` CS chunks, texture/buffer abstractions, format info utilities.
- **Integration role:** Ensures safe initial contents and synchronization, especially for shared textures and default-pool resources.
- **Risks:** Concurrency and flush ordering are critical; host-side pack/copy assumptions (pitch/alignment, single-subresource initial data) are compatibility-sensitive.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_initializer.h`
- **Purpose:** Declares initialization manager API and CS chunk emission helpers.
- **Important symbols/config:** `MaxTransferMemory` (declared but unused in shown code), `MaxTransferCommands`, `EmitCs` template, dual mutexes (`m_mutex`, `m_csMutex`).
- **Dependencies:** Common buffer/texture classes.
- **Integration role:** Encapsulates deferred init command batching and explicit flush control.
- **Risks:** Lock ordering between command emission and flush paths must remain consistent to avoid deadlocks/races.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_interface.cpp`
- **Purpose:** Implements `IDirect3D9Ex`: adapter enumeration, caps/format queries, device creation, parameter validation, optional D3D8 compatibility toggles.
- **Important symbols/config:** `D3D9InterfaceEx`, singleton `g_dxvkInstance`, `CreateDeviceEx`, `ValidatePresentationParameters*`, `Find9On12Args`, options (`enumerateByDisplays`, `dpiAware`, shader model checks).
- **Dependencies:** Adapter/device/window/bridge/interop subsystems, DXVK instance/adapters.
- **Integration role:** Main entry point from app-facing D3D9 API into DXVK D3D9 runtime.
- **Risks:** Behavior must match native D3D9 edge cases; validation and flag normalization differences can break titles.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_interface.h`
- **Purpose:** Declares `D3D9InterfaceEx` public COM surface and internal control toggles.
- **Important symbols/config:** `EnableD3D8CompatibilityMode`, `EnableAdditionalFormats`, `RefreshAdapterFormatTables`, adapter storage.
- **Dependencies:** Adapter/bridge/interop headers plus DXVK instance.
- **Integration role:** Contract for creation/query APIs and compatibility mode controls consumed by bridge/interop code.
- **Risks:** State toggles alter global behavior (format exposure, compatibility), so call timing matters.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_interfaces.h`
- **Purpose:** Defines custom COM interop interfaces and shared structs for Vulkan handle/resource access from D3D9 objects.
- **Important symbols/config:** `ID3D9VkInteropInterface(1)`, `ID3D9VkInteropTexture`, `ID3D9VkInteropDevice`, `ID3D9VkExtSwapchain`, `ID3D9VkExtInterface`, `D3D9VkExtImageDesc`, UUID declarations.
- **Dependencies:** Vulkan types, D3D9 base includes.
- **Integration role:** External extension API surface for apps/tools needing low-level Vulkan interop.
- **Risks:** API misuse can deadlock or violate synchronization (explicitly documented); ABI stability is important.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_interop.cpp`
- **Purpose:** Implements the interop COM interfaces declared above.
- **Important symbols/config:** Handle getters, extension list export, texture image info export, submission queue lock/unlock, explicit layout transitions, resource wait, `CreateImage` + `CreateTextureResource`.
- **Dependencies:** D3D9 interface/device/resource classes, initializer, DXVK resource abstractions.
- **Integration role:** Operational bridge allowing external Vulkan workflows on DXVK-backed D3D9 resources.
- **Risks:** `static_cast`-based resource extraction assumes correct object types; external callers must honor flush/queue lock/transition contracts to avoid hazards.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_interop.h`
- **Purpose:** Declares concrete interop interface implementation classes.
- **Important symbols/config:** `D3D9VkInteropInterface`, `D3D9VkInteropTexture`, `D3D9VkInteropDevice`, `D3D9VkExtInterface`, private `CreateTextureResource` template.
- **Dependencies:** Interop COM declarations, multithread lock wrapper, extension provider.
- **Integration role:** Typed glue between COM entry points and internal DXVK/D3D9 objects.
- **Risks:** Lifetime ownership follows parent interface/device AddRef/Release forwarding; misuse can create dangling assumptions if parent destroyed unexpectedly.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_main.cpp`
- **Purpose:** DLL exports for D3D9 creation, PERF annotation APIs, validator creation, and 9On12 stubs.
- **Important symbols/config:** `CreateD3D9`, `Direct3DCreate9`, `Direct3DCreate9Ex`, `Direct3DCreate9On12*` warnings, `D3D9GlobalAnnotationList`, global `Logger`.
- **Dependencies:** `d3d9_interface`, shader validator, annotation system, DXVK instance.
- **Integration role:** External module entry surface loaded by applications.
- **Risks:** Several exports are stubs/no-ops by design; app compatibility may depend on tolerant behavior.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_mem.cpp`
- **Purpose:** Implements custom CPU memory allocator for D3D9 resources; two paths: Win32 32-bit mapped-chunk allocator (`D3D9_ALLOW_UNMAPPING`) and fallback malloc allocator.
- **Important symbols/config:** `D3D9MemoryAllocator`, `D3D9MemoryChunk`, `D3D9Memory`; chunk size `64 MiB`; mapping/allocation granularity handling; atomic memory stats.
- **Dependencies:** Platform APIs (`CreateFileMappingA`, `MapViewOfFile`) and DXVK sync/log/util helpers.
- **Integration role:** Supplies host-visible allocation strategy and telemetry used by D3D9 allocator/HUD.
- **Risks:** Complex map/unmap reference counting and range coalescing; platform-specific path only on 32-bit Windows increases test matrix complexity.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_mem.h`
- **Purpose:** Declares allocator/memory classes for both mapped-chunk and fallback implementations.
- **Important symbols/config:** `D3D9_ALLOW_UNMAPPING` compile gate, `D3D9ChunkSize`, `D3D9MemoryRange`, `D3D9MappingRange`, allocator API (`Alloc`, `Map`, `Unmap`, stats).
- **Dependencies:** Thread/mutex utilities and Win32 base headers on enabled path.
- **Integration role:** Shared allocator contract for resource code and HUD metrics.
- **Risks:** Build-configuration-dependent behavior differences can hide bugs across architectures/platforms.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_monitor.cpp`
- **Purpose:** Swapchain/display-format policy helpers for adapter/mode/backbuffer compatibility and bit-depth reporting.
- **Important symbols/config:** `GetMonitorFormatBpp`, `IsSupportedAdapterFormat`, `IsSupportedModeFormat`, `IsSupportedBackBufferFormat` overloads.
- **Dependencies:** D3D9 format enum and logger.
- **Integration role:** Used by adapter mode enumeration and device-type checks to emulate native D3D9 constraints.
- **Risks:** Policy mismatches with native drivers can break launcher/settings tools or mode selection logic.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_monitor.h`
- **Purpose:** Declares monitor/mode helper APIs and conversion helpers between D3D9 mode structs and WSI mode structs.
- **Important symbols/config:** `ConvertDisplayMode` overloads, dependency on `GetMonitorFormatBpp`.
- **Dependencies:** WSI window/monitor abstractions and D3D9 format helpers.
- **Integration role:** Boundary translation between DXVK WSI and D3D9-facing display mode APIs.
- **Risks:** Refresh-rate conversion uses integer division; subtle precision behavior differences from native stack may occur.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_multithread.cpp`
- **Purpose:** Minimal constructor implementation for D3D9 multithread protection wrapper.
- **Important symbols/config:** `D3D9Multithread::D3D9Multithread(BOOL Protected)` initializes `m_protected`.
- **Dependencies:** `d3d9_device.h` for class declaration context.
- **Integration role:** Part of device thread-safety infrastructure.
- **Risks:** No logic here; behavior depends on surrounding lock implementation in other files.



