# Research: sources/gaming/dxvk/src/d3d9/d3d9_shader_validator.cpp

Source group: `group-017806-1c159f19e0e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_multithread.h`
- **Purpose:** Lightweight D3D9 device/context locking wrappers for optional multithread protection.
- **Important symbols/config:**
  - `D3D9DeviceLock`: move-only RAII lock around `sync::RecursiveSpinlock*`.
  - `D3D9Multithread`: stores `m_protected` and `m_mutex`; `AcquireLock()` returns locked or empty guard.
- **Dependencies:** `d3d9_include.h`, `sync::RecursiveSpinlock`.
- **Integration role:** Used by device-facing APIs to cheaply enforce D3D9-style thread protection when enabled.
- **Risks/study notes:** Manual move assignment unlocks current mutex before taking new one; correctness depends on never copying. Empty-lock path means call sites must not assume locking always occurs.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_names.cpp`
- **Purpose:** Stringification helpers for debug/log output of D3D9 enums.
- **Important symbols/config:**
  - `operator<<(std::ostream&, D3D9Format)`.
  - `operator<<(std::ostream&, D3DRENDERSTATETYPE)`.
  - Uses `ENUM_NAME` / `ENUM_DEFAULT` macro pattern.
- **Dependencies:** `d3d9_format.h`, D3D9 enums/types, iostream.
- **Integration role:** Centralized human-readable logging/diagnostics for formats and render states.
- **Risks/study notes:** Maintenance-heavy exhaustive switch lists; new enum values can silently fall to default path if not added.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_names.h`
- **Purpose:** Declares stream operators for D3D9 format and render-state enum names.
- **Important symbols/config:** Two `operator<<` overload declarations.
- **Dependencies:** `d3d9_include.h`.
- **Integration role:** Shared interface so logging code can include names without depending on implementation.
- **Risks/study notes:** Minimal; consistency depends on `d3d9_names.cpp` coverage.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_on_12.cpp`
- **Purpose:** Partial `IDirect3DDevice9On12` bridge implementation.
- **Important symbols/config:**
  - COM forwarding (`QueryInterface/AddRef/Release`) to `D3D9DeviceEx`.
  - `GetD3D12Device`, `UnwrapUnderlyingResource`: stubs returning `E_NOINTERFACE`.
  - `ReturnUnderlyingResource`: flush/sync path via `FlushAndSync9On12()`.
- **Dependencies:** `d3d9_on_12.h`, `d3d9_device.h`, `Logger`.
- **Integration role:** Compatibility surface for apps probing D3D9On12 APIs; currently mostly non-functional.
- **Risks/study notes:** Stubbed methods may break apps expecting real D3D12 interop.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_on_12.h`
- **Purpose:** Declares `D3D9On12` COM class implementing `IDirect3DDevice9On12`.
- **Important symbols/config:** `m_device` back-pointer; declarations for interop methods.
- **Dependencies:** `d3d9_include.h`.
- **Integration role:** Type boundary for D3D9On12 exposure.
- **Risks/study notes:** Behavior depends entirely on cpp stubs/forwarding.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_options.cpp`
- **Purpose:** Parses runtime config into `D3D9Options` with defaults, clamps, and driver-based heuristics.
- **Important symbols/config:**
  - `parsePciId` parses 4-hex-digit override IDs.
  - Loads many `d3d9.*` and `d3d8.scaleDref` options.
  - Clamps: `shaderModel` to `[0,3]`, `samplerLodBias` to `[-2,1]`.
  - `hasMulz` heuristic influences `d3d9FloatEmulation` and `useFP16`.
  - Reads `DXVK_SHADER_DUMP_PATH`.
- **Dependencies:** config system, adapter driver-ID checks, `util_math`.
- **Integration role:** Central policy input for device behavior, compatibility hacks, and perf toggles.
- **Risks/study notes:** Option interactions are complex; driver-version thresholds may age. Type mismatch risk (`int32_t` sources assigned to unsigned fields in header).

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_options.h`
- **Purpose:** Defines D3D9 runtime option schema consumed across the backend.
- **Important symbols/config:** `D3D9FloatEmulation`, large `D3D9Options` struct with documented compatibility/perf flags.
- **Dependencies:** `config.h`, `dxvk_device.h`.
- **Integration role:** Shared contract for option-driven behavior in device/swapchain/shader/resource code.
- **Risks/study notes:** High blast radius for defaults; comments reveal many game-specific workarounds worth cross-referencing.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_query.cpp`
- **Purpose:** Implements `IDirect3DQuery9` over DXVK events/queries.
- **Important symbols/config:**
  - Supports event, occlusion, timestamp, disjoint, frequency, vcache (limited).
  - State machine: `INITIAL/BEGUN/ENDED/CACHED`.
  - `Issue`, `GetData`, `GetQueryData`, `Begin`, `End`, `QuerySupported`.
  - `m_resetCtr` atomic tracks in-flight resets; stall detection via bit-popcount mask.
- **Dependencies:** `d3d9_device.h`, `DxvkContext`, DXVK query/event objects.
- **Integration role:** GPU/CPU sync and query semantics for D3D9 apps.
- **Risks/study notes:** Concurrency and state transitions are subtle; `GetData` flush behavior and cached path are critical for perf and correctness.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_query.h`
- **Purpose:** Declares D3D9 query object API and internal state/data structures.
- **Important symbols/config:**
  - `D3D9_VK_QUERY_STATE`, `D3D9_QUERY_DATA` union.
  - `MaxGpuQueries=2`, `MaxGpuEvents=1`.
  - Stall tracking (`m_stallMask`, `NotifyStall`).
- **Dependencies:** `d3d9_device_child.h`, `dxvk_context.h`.
- **Integration role:** Interface and storage layout backing `d3d9_query.cpp`.
- **Risks/study notes:** Union copy size assumptions rely on callers passing correct `dwSize`.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_resource.h`
- **Purpose:** Generic base for D3D9 resources with private data and priority behavior.
- **Important symbols/config:**
  - Implements `Set/Get/FreePrivateData`.
  - Priority rules differ for D3D9 vs D3D9Ex pools.
  - Stores `m_pool`, `m_priority`, `m_isExtended`.
- **Dependencies:** `D3D9DeviceChild`, `ComPrivateData`.
- **Integration role:** Shared COM-resource behavior for textures/surfaces/volumes/etc.
- **Risks/study notes:** Correct mapping of DXGI errors to D3D9 HRESULTs is compatibility-sensitive.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_shader.cpp`
- **Purpose:** Shader compilation pipeline: DXBC/SM3 analysis to SPIR-V, caching, and optional dumps.
- **Important symbols/config:**
  - `D3D9SpecializationConstantLayout` bridges D3D9 spec-constant bit layout.
  - `D3D9ShaderConverter` (IR path) wraps `dxbc_spv::sm3::Converter`.
  - `D3D9CommonShader` chooses IR vs legacy compile path (`useDxbcSpirv` option).
  - `D3D9ShaderModuleSet::GetShaderModule` provides thread-safe dedup cache.
- **Dependencies:** `d3d9_caps/device/util`, `dxso` pipeline, `sm3` converter stack.
- **Integration role:** Core shader backend for programmable and fixed-function-emulated rendering.
- **Risks/study notes:** Resource index mapping must stay aligned with descriptor layout; cache race path intentionally allows duplicate compile then dedups.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_shader.h`
- **Purpose:** Declares shader abstractions, resource-binding mapping, shader COM wrappers, and module cache.
- **Important symbols/config:**
  - `D3D9ShaderOptions` (packed size asserted to 3).
  - `D3D9ShaderResourceMapping` computes CBV/texture binding slots.
  - `D3D9CommonShader`, template `D3D9Shader<Base>`, concrete VS/PS classes.
  - `D3D9ShaderModuleSet` cache map keyed by `DxvkShaderHash`.
- **Dependencies:** dxso, dxvk shader APIs, D3D9 resource/memory utilities, shader analysis.
- **Integration role:** Shared shader object model exposed through D3D9 COM interfaces.
- **Risks/study notes:** Binding-slot math is foundational; any change must be synchronized with SPIR-V generation and pipeline layouts.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_shader_analysis.cpp`
- **Purpose:** Parses SM3 bytecode to derive metadata needed before compilation/runtime binding.
- **Important symbols/config:**
  - Tracks constants usage/counts, dynamic constant access, immediate defs.
  - Builds sampler mask, render-target mask, image view types, vertex input signature.
  - Computes fixed-function flat-shading mask via reserved semantic locations.
- **Dependencies:** `sm3::Parser`, fixed-function semantic conventions, logging.
- **Integration role:** Feeds shader creation and runtime state setup with compact analysis outputs.
- **Risks/study notes:** Opcode handling completeness is critical; semantic/location assumptions must match compiler/linker behavior.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_shader_analysis.h`
- **Purpose:** Declares shader analysis data model and API.
- **Important symbols/config:** `D3D9ImmediateConstants`, `D3D9ShaderConstantsInfo`, masks/signatures, `D3D9ShaderAnalysis` methods.
- **Dependencies:** util vectors, SM3 parser/types, Vulkan view types.
- **Integration role:** Typed contract consumed by shader module creation and state code.
- **Risks/study notes:** `operator bool` uses `m_length!=0`; parse failures and empty shaders both map to false.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_shader_validator.cpp`
- **Purpose:** Implements `IDirect3DShaderValidator9` stateful validator/emulator for shader token streams.
- **Important symbols/config:**
  - State machine: `Begin -> ValidatingHeader -> ValidatingInstructions -> EndOfShader`.
  - Checks call order, header/end token shape, PS3 input register index (<10).
  - Uses `DxsoDecodeContext` for instruction decoding.
  - Reports via callback and logger with message IDs.
- **Dependencies:** validator header, DXSO decoder infrastructure, logger.
- **Integration role:** Compatibility layer for apps/tooling that invoke D3D9 shader validator interface.
- **Risks/study notes:** Instruction-length validation intentionally disabled due decoder limitations; may miss malformed bytecode classes.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_shader_validator.h`
- **Purpose:** Declares validator interfaces, message IDs, states, and concrete class.
- **Important symbols/config:** `D3D9ShaderValidatorMessage`, `D3D9ShaderValidatorState`, callback signature, `IDirect3DShaderValidator9`.
- **Dependencies:** D3D9 include, DXSO decode headers.
- **Integration role:** Public/COM-facing contract for validator behavior.
- **Risks/study notes:** Returns `S_OK` for `QueryInterface` regardless `riid` (in cpp), matching permissive behavior but atypical COM strictness.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_spec_constants.h`
- **Purpose:** Defines packed specialization-constant schema and runtime extraction helpers for D3D9 shader behavior.
- **Important symbols/config:**
  - `D3D9SpecConstantId` huge enum encoding sampler/fog/FF-stage/state knobs.
  - `D3D9SpecializationInfo::Layout` maps each ID to `(dword, bitOffset, bitCount)`.
  - `set/get` helpers edit packed `data[MaxSpecDwords]`.
  - `D3D9ShaderSpecConstantManager` reads either spec constants or spec-UBO fallback.
- **Dependencies:** SPIR-V module builder, `MaxNumSpecConstants` (from included context).
- **Integration role:** Core bridge between D3D9 dynamic state and pipeline specialization/permutation control.
- **Risks/study notes:** Bit-packing correctness is high-risk; one offset error can silently miscompile many state combinations.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_state.cpp`
- **Purpose:** Minimal implementation for templated D3D9 state container ctor/dtor.
- **Important symbols/config:**
  - Initializes `streamFreq` to 1 and `enabledLightIndices` to `max`.
  - Destructor releases tracked texture private refs via `TextureChangePrivate`.
  - Explicit template instantiations for `dynamic_item`/`static_item`.
- **Dependencies:** `d3d9_state.h`.
- **Integration role:** Ensures baseline state invariants and proper texture ref cleanup.
- **Risks/study notes:** Destructor relies on `textures` existence semantics (`dynamic_item` lazy allocation).

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_state.h`
- **Purpose:** Defines full D3D9 pipeline/device state model and helper abstractions.
- **Important symbols/config:**
  - Extensive structs for FF shader keys/data, sampler info, clip planes, lights.
  - `dynamic_item` (lazy-allocated capture state) vs `static_item` (always-present device state).
  - `D3D9State<ItemType>` holds render/sampler/shader/transform/light/constants state.
  - `UpdateStateConstants` templated updater with float-emulation path.
- **Dependencies:** caps, shader/declaration/buffer/surface types, matrix/util libs.
- **Integration role:** Canonical in-memory state for live device and capturable stateblocks.
- **Risks/study notes:** Large mutable aggregate with many bit/array limits; bounds correctness is critical at every caller.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_stateblock.cpp`
- **Purpose:** Implements D3D9 stateblock capture/apply behavior and category-specific capture masks.
- **Important symbols/config:**
  - `Capture()`/`Apply()` with device lock and record-mode guards.
  - Many `Set*` mutators update `m_state` + `m_captures` bitmasks.
  - `CaptureType` configures which states belong to `All/PixelState/VertexState`.
  - Handles D3D9 quirks (e.g., stream offset not captured in some paths via template flag).
- **Dependencies:** device, caps, textures/buffers/shaders/state utilities.
- **Integration role:** Reproduces legacy D3D9 stateblock semantics for app state snapshots/restores.
- **Risks/study notes:** Coverage correctness of capture masks is compatibility-critical; missing one state causes subtle rendering drift.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_stateblock.h`
- **Purpose:** Declares stateblock flags, capture bitsets, and templated apply/capture engine.
- **Important symbols/config:**
  - `D3D9CapturedStateFlag`, `D3D9StateCaptures`.
  - `D3D9StateBlock` with `ApplyOrCapture` templates and shader-constant helpers.
  - `ConvertStateBlockType` maps D3D enums.
- **Dependencies:** device/state headers, bit utilities.
- **Integration role:** Main structural logic tying captured bit masks to setter replay.
- **Risks/study notes:** Template replay loops assume bitset dword layout and bounds align with state arrays.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_subresource.h`
- **Purpose:** Base class for texture subresources (surfaces/volumes) with container/base-texture ownership model.
- **Important symbols/config:**
  - Redirects `AddRef/Release` to base texture when present.
  - Lazy creation/caching of RTV and DSV views by usage/layout.
  - `GetContainer`, `PreLoad`, `GetSubresource`, `Swap`.
- **Dependencies:** `D3D9Resource`, `D3D9CommonTexture`, DXVK image views.
- **Integration role:** Shared glue between D3D9 subresource COM objects and underlying image resources.
- **Risks/study notes:** Ownership split (`m_baseTexture == nullptr` owns `m_texture`) must remain invariant to avoid leaks/double frees.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_surface.cpp`
- **Purpose:** Implements `IDirect3DSurface9` behavior (desc/lock/DC/private refs/interops).
- **Important symbols/config:**
  - Constructors for standalone/shared/base-texture-backed surfaces.
  - `LockRect` performs D3D9/D3D8-compatible rect validation and lock semantics.
  - `GetDC`/`ReleaseDC` via `D3DKMTCreateDCFromMemory` fallback path.
  - `QueryInterface` exposes `ID3D9VkInteropTexture`.
- **Dependencies:** texture/swapchain/device, win32 compat/GDI helpers.
- **Integration role:** Fundamental 2D subresource API used by render targets, textures, and swapchain buffers.
- **Risks/study notes:** Lock validation has many edge-case branches; platform-specific DC path can fail or diverge on non-standard environments.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_surface.h`
- **Purpose:** Surface class declaration and small helpers.
- **Important symbols/config:** `GetSurfaceExtent`, `ClearContainer`, private `HDC`/bitmap handles.
- **Dependencies:** subresource/common texture/GDI utilities.
- **Integration role:** Interface definition for surface object lifecycle and GPU/CPU access.
- **Risks/study notes:** Handle lifetime tied to `GetDC/ReleaseDC` discipline.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_swapchain.cpp`
- **Purpose:** Full D3D9 swapchain implementation: present/reset/fullscreen/backbuffers/gamma/frontbuffer/HDR/colorspace/latency.
- **Important symbols/config:**
  - `Present` path computes effective interval, updates window context, optional GDI fallback.
  - Backbuffer creation/rotation logic (`SwapWithFrontBuffer`, optional `extraFrontbuffer`).
  - `GetFrontBufferData` supports resolve/blit/format conversion into system-memory surfaces.
  - Fullscreen transitions (`Enter/Leave/Change/RestoreDisplayMode`) with window proc hooks.
  - Gamma ramp validation/application, latency tracker integration, HUD items.
  - `D3D9VkExtSwapchain` extension for colorspace/HDR metadata/output descriptor.
- **Dependencies:** presenter/WSI/window/monitor/HUD/blitter/device/surface subsystems.
- **Integration role:** Central presentation bridge from D3D9 rendering to Vulkan WSI.
- **Risks/study notes:** Very high complexity and platform branching; buffer-rotation semantics and fallback paths are major compatibility/perf risk areas.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_swapchain.h`
- **Purpose:** Declares swapchain and Vulkan-extension interfaces plus window-context state.
- **Important symbols/config:**
  - `D3D9SwapChainEx` API, internal fields for presenters/backbuffers/latency/gamma/colorspace.
  - `D3D9VkExtSwapchain` extension interface methods.
  - Helpers: `SwapWithFrontBuffer`, `GetFrontBuffer`, present parameter normalization.
- **Dependencies:** device/format headers, HUD, swapchain blitter, WSI.
- **Integration role:** Structural contract for presentation subsystem.
- **Risks/study notes:** Internal invariants (buffer ordering, `m_wctx` validity, frame IDs) are critical for correctness.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_swvp_emu.cpp`
- **Purpose:** Generates and caches SPIR-V geometry shaders to emulate software vertex processing export.
- **Important symbols/config:**
  - Vertex declaration hash/equality (`D3D9VertexDeclHash/Eq`).
  - `ClassifyDecltype` maps D3D decl types to conversion classes/flags.
  - `D3D9SWVPEmulatorGenerator` builds SPIR-V: reads vertex inputs, packs/transcodes, writes to storage buffer.
  - `D3D9SWVPEmulator::GetShaderModule` cache + optional shader dump.
- **Dependencies:** device/vertex decl, SPIR-V builder, DXVK shader APIs.
- **Integration role:** Specialized path for SWVP mode where transformed vertex data must be exported.
- **Risks/study notes:** DEC3/UDEC3N marked TODO (ignored with warning); type conversion/packing correctness is sensitive.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_swvp_emu.h`
- **Purpose:** Declares SWVP emulator types and cache container.
- **Important symbols/config:**
  - `D3D9SwvpEmuArgs` push data.
  - Compact vertex element representation and lookup key type.
  - `D3D9SWVPEmulator` cache map and `GetShaderModule`.
- **Dependencies:** D3D9 include, DXVK shader type, unordered_map.
- **Integration role:** Public-facing interface for requesting SWVP emulation shader modules.
- **Risks/study notes:** Bitfield widths in `D3D9CompactVertexElement` assume D3D decl value ranges fit.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_texture.cpp`
- **Purpose:** Implements D3D9 texture COM classes (2D/3D/cube) on top of common texture/subresource logic.
- **Important symbols/config:**
  - `QueryInterface` paths include `ID3D9VkInteropTexture`.
  - Level access (`GetLevelDesc`, `GetSurfaceLevel/GetVolumeLevel/GetCubeMapSurface`), lock/unlock wrappers.
  - Dirty tracking (`AddDirtyRect/AddDirtyBox`) with managed-texture upload marking and mapped-texture touch.
- **Dependencies:** `d3d9_texture.h`, util helpers, common texture/subresource APIs.
- **Integration role:** Main texture object surface exposed to D3D9 applications.
- **Risks/study notes:** Dirty-region behavior intentionally broad for compatibility (may increase upload work); bounds checks are strict per resource type.

---

### FILE: `sources/gaming/dxvk/src/d3d9/d3d9_texture.h`
- **Purpose:** Declares templated base texture implementation and concrete 2D/3D/cube texture classes.
- **Important symbols/config:**
  - `D3D9BaseTexture<SubresourceType,...>` constructs in-place subresource objects for all slices/mips.
  - LOD/mipmap controls (`SetLOD`, autogen filter, `GenerateMipSubLevels`).
  - Utility accessors: `GetCommonTexture`, `TextureRefPrivate`, `TextureChangePrivate`.
- **Dependencies:** device/surface/volume/util headers, STL containers.
- **Integration role:** Core object model connecting D3D9 texture COM APIs to `D3D9CommonTexture` resource management.
- **Risks/study notes:** Manual placement-new/destruction demands strict lifetime discipline; helper casts rely on stable layout assumptions across texture types.

