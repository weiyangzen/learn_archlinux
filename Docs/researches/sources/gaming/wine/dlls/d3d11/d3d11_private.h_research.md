# Research: sources/gaming/wine/dlls/d3d11/d3d11_private.h

Source group: `group-018607-598e5a5b4f2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3d11/Makefile.in`
- **Purpose:** Build manifest for `d3d11.dll` Wine module.
- **Important symbols/config:** `MODULE=d3d11.dll`, `IMPORTLIB=d3d11`, `IMPORTS=dxguid uuid dxgi wined3d`, `EXTRAINCL=$(VKD3D_PE_CFLAGS)`, version metadata, and source list (`async.c`, `buffer.c`, `d3d11_main.c`, etc.).
- **Dependencies:** Core links are DXGI + WineD3D; VKD3D include flags indicate shader/signature interoperability hooks.
- **Integration role:** Declares the compilation unit boundary and external import surface for the D3D11 implementation DLL.
- **Risks:** Build/link regressions if imports or `EXTRAINCL` drift from code usage.
- **Study notes:** Use as quick map of implementation split; source list aligns with object families (resource, shader, state, view, device).

## `sources/gaming/wine/dlls/d3d11/async.c`
- **Purpose:** Implements D3D11/D3D10 query & asynchronous objects (`ID3D11Query`, `ID3D10Query`) on top of `wined3d_query`.
- **Important symbols/config:** `struct d3d_query`, dual vtables (`d3d11_query_vtbl`, `d3d10_query_vtbl`), `d3d_query_init()`, `d3d_query_create()`, query type map from `D3D11_QUERY_*` to `WINED3D_QUERY_TYPE_*`.
- **Dependencies:** `wined3d_query_*`, `wined3d_mutex_*`, private-store helpers (`d3d_get/set_private_data`), device COM lifetime via `ID3D11Device5`.
- **Integration role:** Bridges API-level query semantics (including D3D10 compatibility and predicate typing) into WineD3D backend query objects.
- **Risks:** Size/format translation path in `d3d10_query_GetData()` for pipeline stats is easy to break; partial `MiscFlags` handling (`FIXME` ignore); strict type validation can reject app edge cases.
- **Study notes:** Reference pattern is consistent across module: COM wrapper owns private store + backend object, backend parent callback frees wrapper data.

## `sources/gaming/wine/dlls/d3d11/buffer.c`
- **Purpose:** Implements D3D11/D3D10 buffer COM objects and creation/validation.
- **Important symbols/config:** `struct d3d_buffer`, `validate_buffer_desc()`, `d3d_buffer_init()`, `d3d_buffer_create()`, DXGI resource sidecar via `d3d_device_create_dxgi_resource()`.
- **Dependencies:** `wined3d_buffer_create`, `wined3d_resource_map/unmap`, descriptor conversion helpers from `d3d11_private.h`, IDXGI private-data methods.
- **Integration role:** Core resource wrapper translating D3D11 buffer descriptors/access flags into WineD3D and exposing D3D10 compatibility (`Map/Unmap`, desc conversion).
- **Risks:** Stubs for eviction priority; strict structured/raw buffer validation may differ from native tolerance; map flags partially ignored for D3D10 (`FIXME`).
- **Study notes:** Good example of mixed ownership: COM object references device + backend buffer + optional DXGI resource wrapper.

## `sources/gaming/wine/dlls/d3d11/d3d11.spec`
- **Purpose:** Export table for `d3d11.dll` entry points and forwarding/stub status.
- **Important symbols/config:** Exports `D3D11CreateDevice`, `D3D11CreateDeviceAndSwapChain`, `D3D11CoreCreateDevice`, `D3D11CoreRegisterLayers`; many `D3DKMT*` are stubs, some forwarded to `gdi32`.
- **Dependencies:** Loader/export mechanism plus `gdi32` for selected kernel-mode thunk forwards.
- **Integration role:** Defines ABI surface visible to Windows apps; stubbed exports preserve load/runtime compatibility even when unimplemented.
- **Risks:** Stubbed KMT/On12 paths can break apps expecting deeper implementation; mismatched calling convention/signature here is high-impact.
- **Study notes:** Use together with `d3d11_main.c` to map implemented exports vs placeholders.

## `sources/gaming/wine/dlls/d3d11/d3d11_main.c`
- **Purpose:** Implements top-level D3D11 creation APIs and DXGI layer registration.
- **Important symbols/config:** `D3D11CoreRegisterLayers()`, `D3D11CoreCreateDevice()`, internal `d3d11_create_device()`, `D3D11CreateDevice*`, `D3D11On12CreateDevice()` stub.
- **Dependencies:** DXGI factory/adapter APIs, `DXGID3D10CreateDevice`, `d3d_device_init`-driven layered device model, module handle acquisition for d3d10core path.
- **Integration role:** Entry-point orchestrator selecting adapters/driver type, creating underlying DXGI device, and returning D3D11 interfaces + optional immediate context/swapchain.
- **Risks:** WARP/NULL/On12 incomplete (`FIXME`/`E_NOTIMPL`); fallback logic may diverge from Windows behavior; hook-sensitive note indicates compatibility constraints.
- **Study notes:** Critical control-flow file for startup failures; inspect here first when app cannot create device/swapchain.

## `sources/gaming/wine/dlls/d3d11/d3d11_private.h`
- **Purpose:** Internal contract for the whole `d3d11` DLL: structs, helper prototypes, cross-file conversions, and backend interop declarations.
- **Important symbols/config:** Central object structs (`d3d_device`, `d3d11_device_context`, `d3d_buffer`, `d3d_query`, shader/state/view wrappers), conversion helpers (`wined3d_*_from_d3d11`, d3d10↔d3d11 flag conversions), layered device enums/structs.
- **Dependencies:** DXGI/D3D headers, WineD3D and WineDXGI, RB tree utilities.
- **Integration role:** Establishes consistent dual-interface pattern (D3D11 + D3D10 views over one backend object) and shared lifetime/private-data model across compilation units.
- **Risks:** ABI-sensitive struct layouts and interface assumptions; unsafe cast helpers rely on exact vtable identity.
- **Study notes:** Treat as architecture map; each `.c` file usually fills one object family declared here.

## `sources/gaming/wine/dlls/d3d11/decoder.c`
- **Purpose:** Implements `ID3D11VideoDecoder` wrapper and creation path to WineD3D decoder.
- **Important symbols/config:** `d3d11_video_decoder_vtbl`, `d3d_video_decoder_create()`, H.264 `DXVA_ModeH264_VLD_NoFGT` handling with `ConfigBitstreamRaw` special-case.
- **Dependencies:** `wined3d_decoder_create/decref`, `wined3d_private_store`, DXVA GUIDs and decoder config structures.
- **Integration role:** Video decode bridge from D3D11 video APIs to backend decoder capabilities.
- **Risks:** `GetCreationParameters` and `GetDriverHandle` unimplemented; limited codec/config translation currently explicit for H.264 path.
- **Study notes:** Newer code (2024 copyright) and likely evolving; expect rapid behavioral changes.

## `sources/gaming/wine/dlls/d3d11/inputlayout.c`
- **Purpose:** Implements input-layout objects and translates D3D11 input declarations against shader input signatures.
- **Important symbols/config:** `d3d11_input_layout_to_wined3d_declaration()`, signature parsing via `vkd3d_shader_parse_input_signature`, semantic matching (`find_input_element`, system-value exclusions).
- **Dependencies:** VKD3D shader parsing library, `wined3d_vertex_declaration_create`, private store + device lifetime utilities.
- **Integration role:** Validates and compiles vertex input contract between app-provided layout and shader bytecode before backend draw usage.
- **Risks:** Strict semantic matching can reject layouts some apps rely on; stream-index nonzero input signatures currently treated as unsupported in matching path.
- **Study notes:** Key failure point for `CreateInputLayout`; logs include missing semantic details.

## `sources/gaming/wine/dlls/d3d11/shader.c`
- **Purpose:** Implements shader COM wrappers and creation for VS/HS/DS/GS/PS/CS plus `ID3D11ClassLinkage`.
- **Important symbols/config:** Per-stage `*_vtbl`, `*_init`, `*_create`; GS stream-output validation (`validate_stream_output_entries`) and `d3d_geometry_shader_init()` SO descriptor setup.
- **Dependencies:** `wined3d_shader_create_*` family, private-store helpers, device refcount/lifetime conventions, D3D10 compatibility interfaces for VS/GS/PS.
- **Integration role:** Main bridge from DXBC bytecode and stage-specific state to backend shader objects; enforces many API validation rules at creation time.
- **Risks:** Several class-linkage methods stubbed (`E_NOTIMPL`); SO validation strictness and FL-gated checks can cause app compatibility issues; unsupported interfaces return `E_NOINTERFACE`.
- **Study notes:** Repeated object pattern is highly consistent; geometry shader path is the densest logic and best place to study validation style.

## `sources/gaming/wine/dlls/d3d11/state.c`
- **Purpose:** Implements blend/depth-stencil/rasterizer/sampler state objects for D3D11 + D3D10 compatibility.
- **Important symbols/config:** State creation functions (`d3d_blend_state_create`, `d3d_depthstencil_state_create`, `d3d_rasterizer_state_create`, `d3d_sampler_state_create`), RB-tree dedup/caching keyed by normalized descriptors, conversion helpers to WineD3D enums/descs.
- **Dependencies:** Wine RB tree cache infra, `wined3d_*_state_create`/`wined3d_sampler_create`, private store and backend parent callbacks for cleanup/removal.
- **Integration role:** Provides immutable state-object cache and translation layer that minimizes duplicate backend state allocations.
- **Risks:** Ignored features (`LogicOp`, `MultisampleEnable`, `ForcedSampleCount`, conservative rasterization) can cause rendering mismatches; descriptor normalization correctness is critical for cache key stability.
- **Study notes:** Good file for understanding Wine’s state-object interning strategy and lifetime coupling between cache entry and backend object callbacks.

