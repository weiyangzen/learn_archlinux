# Research: sources/gaming/dxvk/src/d3d8/d3d8_wrapped_object.h

Source group: `group-017803-a3579b43cfa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/src/d3d8/d3d8.def`
- **Purpose:** Windows module-definition export list for the `D3D8.DLL` ABI.
- **Important symbols:** `ValidatePixelShader`, `ValidateVertexShader`, `DebugSetMute`, `Direct3DCreate8` with fixed ordinals `@2-@5`.
- **Integration / risks / study notes:** Must stay aligned with actual extern "C" implementations in `d3d8_main.cpp`; ordinal drift would break consumers that import by ordinal.

## `sources/gaming/dxvk/src/d3d8/d3d8.sym`
- **Purpose:** ELF/Unix symbol visibility script for non-Windows builds.
- **Important symbols:** Same four public entry points as `.def`; all else forced `local`.
- **Integration / risks / study notes:** Keeps Linux/Wine export surface minimal and compatible; mismatch vs `.def` can create platform-specific runtime behavior differences.

## `sources/gaming/dxvk/src/d3d8/d3d8_batch.h`
- **Purpose:** Draw-call batching path for D3D8 `DrawPrimitive` traffic, plus CPU-side batch vertex buffer.
- **Important symbols/config:** `D3D8BatchBuffer`, `D3D8Batcher`, `StateChange()`, primitive normalization (`LINESTRIP->LINELIST`, `TRIANGLEFAN->TRIANGLELIST`), cached `Batch` array sized by `D3DPT_COUNT`.
- **Dependencies:** Uses `D3D8VertexBuffer`, `D3D8IndexBuffer`, `IDirect3DDevice9::DrawIndexedPrimitiveUP`.
- **Integration / risks / study notes:** Batching is flushed on state/index/stream changes; correctness depends on complete `StateChange()` coverage in device code. Index rewrite (`index -= MinVertex`) and degenerate-strip stitching are key hotspots for off-by-one/overflow issues.

## `sources/gaming/dxvk/src/d3d8/d3d8_buffer.cpp`
- **Purpose:** Thin implementation glue for D3D8 vertex/index buffer wrapper concrete classes.
- **Important symbols:** `D3D8VertexBuffer::GetType/GetDesc`, `D3D8IndexBuffer::GetType/GetDesc`.
- **Dependencies / integration:** Delegates directly to wrapped D3D9 buffer descriptors via reinterpret cast of descriptor structs.
- **Risks / study notes:** Relies on binary-compatible descriptor layout assumptions between D3D8 and D3D9 structs.

## `sources/gaming/dxvk/src/d3d8/d3d8_buffer.h`
- **Purpose:** Generic D3D8 buffer wrapper template over D3D9 buffer interfaces, with lock behavior compatibility options.
- **Important symbols/config:** `D3D8Buffer<D3D9,D3D8>`, `m_options->forceLegacyDiscard` handling, `D3D8VertexBuffer`, `D3D8IndexBuffer`.
- **Dependencies:** `D3D8Resource`, `D3D8Options`, D3D9 `Lock/Unlock/PreLoad`.
- **Integration / risks / study notes:** `forceLegacyDiscard` can clear `D3DLOCK_DISCARD` unless buffer is dynamic+writeonly; this is behavioral emulation and can affect app performance/correctness expectations.

## `sources/gaming/dxvk/src/d3d8/d3d8_caps.h`
- **Purpose:** Small central constants for D3D8 caps/state semantics.
- **Important symbols:** `MAX_TEXTURE_STAGES=8`, `MAX_STREAMS=16`, `ZBIAS_SCALE` and inverse.
- **Integration / risks / study notes:** `ZBIAS_SCALE` is used to remap integer D3D8 Z bias to D3D9 float depth bias in render-state translation.

## `sources/gaming/dxvk/src/d3d8/d3d8_device.cpp`
- **Purpose:** Core `IDirect3DDevice8` implementation backed by `IDirect3DDevice9`.
- **Important symbols/config:** Constructor bridge query (`IDxvkD3D8Bridge`), `StateChange()` batching flush points, resource creation paths, `CopyRects` pool matrix logic, shader handle model, state block lifecycle, render-state translation (e.g., `ZBIAS`, `EDGEANTIALIAS`, `SOFTWAREVERTEXPROCESSING`), compatibility hacks (`placeP8InScratch`, `shadowPerspectiveDivide`).
- **Dependencies:** Nearly all d3d8 module classes (`surface/texture/buffer/swapchain/state_block/shader`), d3d9 bridge methods (`UpdateTextureFromBuffer`, format support), options, caps helpers.
- **Integration role:** Runtime hub connecting app-facing D3D8 API to D3D9/DXVK internals with D3D8-specific behavior emulation.
- **Risks / study notes:** High complexity and many behavior forks; missing `StateChange()` before a D3D9 state mutation can corrupt batching. `CopyRects` has many edge cases (pool, stretch/asymmetry, compressed data). Shader handle translation and cached state consistency are important regression vectors.

## `sources/gaming/dxvk/src/d3d8/d3d8_device.h`
- **Purpose:** Device class declaration and API surface; state/cache ownership map.
- **Important symbols:** Full D3D8 device method set, `ShouldRecord`, `ShouldBatch`, `LockDevice`, `ResetState`, `RecreateBackBuffersAndAutoDepthStencil`, shader/state-block caches.
- **Dependencies:** Includes almost every D3D8 subsystem header and `d3d9_bridge.h`.
- **Integration / risks / study notes:** Documents internal invariants (batching flush contract, stream/texture arrays sized by caps constants); header-level friend access couples state block/shader helpers to private internals.

## `sources/gaming/dxvk/src/d3d8/d3d8_device_child.h`
- **Purpose:** Common base for device-owned COM objects with parent-device lifetime coupling.
- **Important symbols:** Overridden `AddRef/Release`, `GetDevice`, `GetParent`.
- **Dependencies:** `D3D8WrappedObject`, `D3D8Device`.
- **Integration / risks / study notes:** Object lifetime intentionally refs the parent device on first ref and releases on final ref; errors here can cause leaks or premature device destruction.

## `sources/gaming/dxvk/src/d3d8/d3d8_format.h`
- **Purpose:** D3D8 format classification and size helpers.
- **Important symbols:** `isDXTFormat`, `isDepthStencilFormat`, `isRenderTargetFormat`, `isD3D9ExclusiveFormat`, `getFormatStride`, `getSurfaceSize`.
- **Dependencies:** D3D8/D3D9 enums.
- **Integration / risks / study notes:** Used widely in texture/surface creation validation and size calculations; wrong classification directly changes API return codes and memory copy behavior.

## `sources/gaming/dxvk/src/d3d8/d3d8_include.h`
- **Purpose:** Central include/compat layer that co-hosts D3D8 and namespaced D3D9 headers, UUID declarations, macro normalization, and missing constant shims.
- **Important symbols/config:** `namespace d3d9 { #include <d3d9.h> }`, `DLLEXPORT`, many `#undef`/`#define` compatibility blocks for MinGW/Wine/MSVC.
- **Dependencies:** Platform/compiler-specific preprocessor behavior plus DXVK utility headers.
- **Integration / risks / study notes:** Foundational ABI/compile compatibility file; macro/UUID mistakes here can break build portability or COM `QueryInterface` behavior globally.

## `sources/gaming/dxvk/src/d3d8/d3d8_interface.cpp`
- **Purpose:** `IDirect3D8` root object implementation (adapter enumeration/caching, device creation).
- **Important symbols/config:** `D3D8Interface` ctor enables D3D8 compatibility mode via bridge; pre-caches adapter modes across selected formats; `ValidatePresentationParameters`.
- **Dependencies:** D3D9 core object, D3D8 bridge, `D3D8Device`, option parsing.
- **Integration / risks / study notes:** Adapter mode cache flattens modes across formats; correctness of count/index mapping is critical for `EnumAdapterModes`. Device creation path is entry point for most runtime failures.

## `sources/gaming/dxvk/src/d3d8/d3d8_interface.h`
- **Purpose:** Declaration of D3D8 factory/adapter interface and format policy.
- **Important symbols/config:** `ADAPTER_FORMATS` whitelist (`X8R8G8B8`, `R5G6B5`), `CheckDeviceFormat`/`CheckDepthStencilMatch` D3D8-specific filtering.
- **Dependencies:** `d3d8_util`, `d3d8_options`, `d3d8_format`, d3d9 bridge.
- **Integration / risks / study notes:** Encodes D3D8-vs-D3D9 policy decisions (reject D3D9-exclusive formats, strict RT formats), shaping app-visible capability queries.

## `sources/gaming/dxvk/src/d3d8/d3d8_main.cpp`
- **Purpose:** DLL entrypoint implementations and exported procedural API.
- **Important symbols:** `CreateD3D8`, `Direct3DCreate8`, `ValidatePixelShader`, `ValidateVertexShader`, `DebugSetMute`; global logger instance.
- **Dependencies:** `D3D8Interface`, DXVK logger/string helpers, Win32 heap APIs under `_WIN32`.
- **Integration / risks / study notes:** Export behavior must match `.def/.sym`; shader validators are intentionally lightweight (version/caps checks) and allocate error strings with process heap for Wine test compatibility.

## `sources/gaming/dxvk/src/d3d8/d3d8_multithread.cpp`
- **Purpose:** Constructor implementation for D3D8 multithread lock controller.
- **Important symbols:** `D3D8Multithread::D3D8Multithread(BOOL Protected)`.
- **Dependencies / integration:** Works with `D3D8DeviceLock` and `sync::RecursiveSpinlock`.
- **Risks / study notes:** Small file; semantics are mostly in header inline methods.

## `sources/gaming/dxvk/src/d3d8/d3d8_multithread.h`
- **Purpose:** Lightweight RAII locking primitives for optional D3D8 multithreaded protection.
- **Important symbols:** `D3D8DeviceLock` move-aware unlock semantics, `D3D8Multithread::AcquireLock()`.
- **Dependencies:** `sync::RecursiveSpinlock`.
- **Integration / risks / study notes:** Device methods rely on `LockDevice()` usage discipline; missing lock coverage can cause races when `D3DCREATE_MULTITHREADED` is set.

## `sources/gaming/dxvk/src/d3d8/d3d8_options.cpp`
- **Purpose:** Parser for D3D8 runtime option `forceVsDecl`.
- **Important symbols:** `parseDword`, `D3D8Options::parseVsDecl`.
- **Dependencies:** config/string helpers, logger.
- **Integration / risks / study notes:** Accepts colon/comma/semicolon-separated number pairs `(register,type)`; invalid parse logs warnings and bails early, so malformed config silently disables overrides.

## `sources/gaming/dxvk/src/d3d8/d3d8_options.h`
- **Purpose:** D3D8 config struct loaded from DXVK config source.
- **Important symbols/config:** `forceVsDecl`, `batching`, `placeP8InScratch`, `forceLegacyDiscard`, `shadowPerspectiveDivide`.
- **Dependencies:** `Config`, d3d9 bridge include chain.
- **Integration / risks / study notes:** These flags gate major behavioral compatibility paths in device/buffer/shader code; config defaults are conservative (`false`/empty).

## `sources/gaming/dxvk/src/d3d8/d3d8_resource.h`
- **Purpose:** Generic implementation of D3D8 resource-like methods (`private data`, `priority`) for wrapped objects.
- **Important symbols:** `SetPrivateData/GetPrivateData/FreePrivateData`, `SetPriority/GetPriority`, `ComPrivateData`.
- **Dependencies:** `D3D8DeviceChild`, DXVK private-data utilities.
- **Integration / risks / study notes:** Maps DXGI-style errors to D3D8 codes; priority mutability restricted to `D3DPOOL_MANAGED` to mirror API semantics.

## `sources/gaming/dxvk/src/d3d8/d3d8_shader.cpp`
- **Purpose:** Translation path from D3D8 vertex declaration/shader model syntax to D3D9 vertex declarations + shader tokens.
- **Important symbols:** `TranslateVertexShader8`, register-usage mapping table, token encode helpers, optional declaration override via `forceVsDecl`, swizzle fixups for scalar opcodes.
- **Dependencies:** D3D8 token macros/enums, D3D9 declaration/shader token formats, `D3D8Options`.
- **Integration / risks / study notes:** Critical compatibility layer for programmable VS path; token parsing/encoding and declaration/register mapping correctness directly affects rendering validity.

## `sources/gaming/dxvk/src/d3d8/d3d8_shader.h`
- **Purpose:** Shader translation data structures and function declaration.
- **Important symbols:** `D3D9VertexShaderCode`, `D3D8VertexShaderInfo`, `TranslateVertexShader8(...)`.
- **Dependencies / integration:** Used by `D3D8Device::CreateVertexShader` and shader cache management.
- **Risks / study notes:** `D3D8VertexShaderInfo` stores original D3D8 bytecode copies for query APIs, so lifecycle and deletion must stay coherent.

## `sources/gaming/dxvk/src/d3d8/d3d8_state_block.cpp`
- **Purpose:** D3D8 state block wrapper over D3D9 state blocks with extra capture/apply for D3D8-only cached state.
- **Important symbols:** `D3D8StateBlock::Capture/Apply/SetD3D9`, capture flags for indices/SWVP/streams/textures/shader handles.
- **Dependencies:** `D3D8Device` internals (friend-level access), D3D9 state block object.
- **Integration / risks / study notes:** D3D9 block alone is insufficient; this file ensures D3D8-cached state is restored too. Incomplete capture sets can create subtle replay mismatches.

## `sources/gaming/dxvk/src/d3d8/d3d8_state_block.h`
- **Purpose:** State block type system, capture bitsets, and wrapper API.
- **Important symbols:** `D3D8CapturedStateFlag`, `D3D8StateCaptures`, `D3D8CapturableState`, `ConvertStateBlockType`, setter helpers used during recording.
- **Dependencies:** `d3d8_caps`, flags/bitset utility types, device declarations.
- **Integration / risks / study notes:** Encodes which streams/textures are individually tracked; correctness of bit bookkeeping determines apply behavior fidelity.

## `sources/gaming/dxvk/src/d3d8/d3d8_subresource.h`
- **Purpose:** Base class for texture-attached subresources (surface/volume) with container-driven refcount semantics.
- **Important symbols:** Overridden `AddRef/Release/GetContainer`, `m_container`.
- **Dependencies:** `D3D8Resource`.
- **Integration / risks / study notes:** When attached to a base texture, subresource lifetime is delegated to container object, matching expected D3D object ownership model.

## `sources/gaming/dxvk/src/d3d8/d3d8_surface.cpp`
- **Purpose:** `IDirect3DSurface8` wrapper implementation and temporary blit image support.
- **Important symbols:** `GetDesc`, `LockRect/UnlockRect`, `GetBlitImage/CreateBlitImage`.
- **Dependencies:** `D3D8SurfaceBase`, `D3D8Device`, conversion helpers.
- **Integration / risks / study notes:** `GetBlitImage` lazily creates a D3DPOOL_DEFAULT render target for `CopyRects` GPU->CPU paths; comment notes reset-loss implications.

## `sources/gaming/dxvk/src/d3d8/d3d8_surface.h`
- **Purpose:** Surface class declaration (resource-like despite D3D8 inheritance oddity).
- **Important symbols:** `D3D8Surface` constructors (attached/unattached), `GetBlitImage` API, cached `m_blitImage`.
- **Dependencies:** `d3d8_subresource`.
- **Integration / risks / study notes:** Explicitly models D3D8 interface quirks where `IDirect3DSurface8` exposes resource-style methods.

## `sources/gaming/dxvk/src/d3d8/d3d8_swapchain.cpp`
- **Purpose:** `IDirect3DSwapChain8` wrapper implementation.
- **Important symbols:** ctor backbuffer cache sizing, `Present`, `GetBackBuffer` with lazy wrapped surface cache.
- **Dependencies:** `D3D8Surface`, wrapped D3D9 swapchain.
- **Integration / risks / study notes:** Mirrors device backbuffer caching logic; correctness around `BackBufferCount` and lazy creation affects object identity behavior.

## `sources/gaming/dxvk/src/d3d8/d3d8_swapchain.h`
- **Purpose:** Swapchain wrapper declaration.
- **Important symbols:** `D3D8SwapChain` methods and `m_backBuffers` cache.
- **Dependencies:** `D3D8DeviceChild`, `D3D8Surface`.
- **Integration / risks / study notes:** Thin wrapper; behavior mainly in `.cpp`.

## `sources/gaming/dxvk/src/d3d8/d3d8_texture.cpp`
- **Purpose:** Concrete 2D/3D/cube texture wrappers delegating to D3D9 and exposing D3D8 APIs.
- **Important symbols:** `GetLevelDesc`, `GetSurfaceLevel`/`GetVolumeLevel`/`GetCubeMapSurface`, lock/unlock and dirty region methods.
- **Dependencies:** `D3D8BaseTexture` template machinery, conversion utils.
- **Integration / risks / study notes:** Mostly pass-through; correctness hinges on subresource index mapping implemented in template base.

## `sources/gaming/dxvk/src/d3d8/d3d8_texture.h`
- **Purpose:** Generic base texture template with cached wrapped subresource objects.
- **Important symbols:** `D3D8BaseTexture`, `GetSubresource`, `LookupSubresource`, `CUBE_FACES`, concrete texture subclasses.
- **Dependencies:** `D3D8Resource`, `D3D8Surface`, `D3D8Volume`, C++ type traits.
- **Integration / risks / study notes:** Central for stable COM identity of subresources and lazy creation; incorrect cube index math or cache handling would break caller assumptions.

## `sources/gaming/dxvk/src/d3d8/d3d8_util.h`
- **Purpose:** Core conversion and helper utilities across D3D8 wrapper.
- **Important symbols:** `ConvertCaps8`, `ConvertPresentParameters9`, `ConvertSurfaceDesc8`, `ConvertVolumeDesc8`, sampler-state remap, shader handle encode/decode (`isFVF`, `getShaderHandle`, `getShaderIndex`).
- **Dependencies:** D3D8/9 enums, format helpers.
- **Integration / risks / study notes:** High-impact compatibility logic; small changes alter app-visible caps, present behavior, and shader handle ABI semantics.

## `sources/gaming/dxvk/src/d3d8/d3d8_volume.cpp`
- **Purpose:** `IDirect3DVolume8` wrapper implementation.
- **Important symbols:** `GetDesc`, `LockBox`, `UnlockBox`.
- **Dependencies:** `D3D8VolumeBase`, volume descriptor conversion helper.
- **Integration / risks / study notes:** Straight delegation; validates output pointer for descriptor query.

## `sources/gaming/dxvk/src/d3d8/d3d8_volume.h`
- **Purpose:** Volume wrapper declaration for 3D texture subresources.
- **Important symbols:** `D3D8Volume` methods.
- **Dependencies:** `d3d8_subresource`.
- **Integration / risks / study notes:** Thin class; key behavior inherited from subresource/resource bases.

## `sources/gaming/dxvk/src/d3d8/d3d8_wrapped_object.h`
- **Purpose:** Generic COM wrapper base tying D3D8 interface object to underlying D3D9 object.
- **Important symbols:** `GetD3D9`, nullable helpers, `GetInterface` contract, `QueryInterface` fallback/logging.
- **Dependencies:** DXVK COM helpers and logger.
- **Integration / risks / study notes:** Foundational for all wrappers; exceptions used for unknown interface signaling, so caller paths depend on try/catch behavior.

## `sources/gaming/dxvk/src/d3d8/meson.build`
- **Purpose:** Build recipe for `d3d8` shared library in DXVK.
- **Important symbols/config:** Source list, Windows resource compilation, platform-specific export control (`d3d8.sym` on non-Windows, module defs via `vs_module_defs`).
- **Dependencies:** `lib_d3d9`, `util_dep`, `dxso_dep`, `dxvk_dep`.
- **Integration / risks / study notes:** Export scripts/defs are wired here; packaging (`pkg.generate`) only on non-Windows.

## `sources/gaming/dxvk/src/d3d8/version.rc`
- **Purpose:** Windows version/resource metadata for the DLL.
- **Important symbols:** File/product version `10.0.17763.1`, `FileDescription` “Direct3D 8 Runtime”.
- **Dependencies / integration:** Consumed by resource compiler in Meson (`wrc_generator.process('version.rc')`).
- **Risks / study notes:** Metadata only; no runtime logic, but version strings may matter for diagnostics or compatibility checks by external tools.

