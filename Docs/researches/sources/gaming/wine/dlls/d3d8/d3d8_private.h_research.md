# Research: sources/gaming/wine/dlls/d3d8/d3d8_private.h

Source group: `group-018613-035b7b4dae7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3d8/Makefile.in`
- **Purpose**: Build definition for Wine’s `d3d8.dll` module and import library.
- **Important symbols/configuration**:
  - `MODULE = d3d8.dll`, `IMPORTLIB = d3d8`.
  - `IMPORTS = dxguid uuid wined3d` defines core link-time dependencies.
  - `SOURCES` enumerates D3D8 wrapper implementation units.
- **Dependencies**: `wined3d` backend plus GUID/UUID support libs.
- **Integration role**: Declares compilation boundary for the D3D8 compatibility layer over WineD3D.
- **Risks**: Missing/extra source entries here can silently drop functionality or break exports.
- **Study notes**: Start here to map file-level ownership of API areas (device, buffers, textures, shaders, swapchain).

## `sources/gaming/wine/dlls/d3d8/buffer.c`
- **Purpose**: Implements `IDirect3DVertexBuffer8` and `IDirect3DIndexBuffer8` COM objects.
- **Important symbols/configuration**:
  - Vtables: `Direct3DVertexBuffer8_Vtbl`, `d3d8_indexbuffer_vtbl`.
  - Init paths: `vertexbuffer_init()`, `indexbuffer_init()`.
  - Map/lock translation via `wined3dmapflags_from_d3dmapflags()`.
  - Sysmem handling: vertex buffers may keep both `wined3d_buffer` and GPU `draw_buffer`; index buffer tracks `sysmem`.
  - `discarded` flag filters repeated `D3DLOCK_DISCARD` into `NOOVERWRITE`.
- **Dependencies**: `d3d8_resource_*` private-data helpers, `wined3d_buffer/resource` APIs, parent device lifetime.
- **Integration role**: Core resource bridge between D3D8 buffer semantics and WineD3D memory/access model.
- **Risks**:
  - Lock range uses `offset + size`; correctness depends on caller-provided size conventions.
  - Refcount/lifetime is split across D3D object and underlying wined3d object; easy to regress.
  - Sysmem+GPU dual-buffer path is subtle and used by draw/upload code in `device.c`.
- **Study notes**: Trace `CreateVertexBuffer/CreateIndexBuffer` in `device.c` into these init functions, then follow `draw_buffer/sysmem` consumption in draw paths.

## `sources/gaming/wine/dlls/d3d8/d3d8.spec`
- **Purpose**: Export table for `d3d8.dll`.
- **Important symbols/configuration**:
  - Exports: `Direct3DCreate8`, `ValidatePixelShader`, `ValidateVertexShader`, `D3D8GetSWInfo`, `DebugSetMute`.
- **Dependencies**: Must match implemented stdcall signatures in C files.
- **Integration role**: ABI contract with Windows apps loading `d3d8.dll`.
- **Risks**: Signature/export mismatches break app loading or call stack conventions.
- **Study notes**: Cross-check each export against function behavior in `d3d8_main.c`.

## `sources/gaming/wine/dlls/d3d8/d3d8_main.c`
- **Purpose**: DLL-level entry APIs plus shared D3D8 resource private-data helpers.
- **Important symbols/configuration**:
  - `Direct3DCreate8()` allocates and initializes `struct d3d8` via `d3d8_init()`.
  - `ValidateVertexShader()` / `ValidatePixelShader()` perform minimal version/caps checks and optional error-string allocation.
  - `D3D8GetSWInfo()` is stubbed (`FIXME`).
  - `d3d8_resource_init/set/get/free/cleanup` wrap `wined3d_private_store`.
- **Dependencies**: `HeapAlloc`, `wined3d_private_store_*`, global wined3d mutex.
- **Integration role**: Entrypoint layer and shared utility for all resource-like COM objects.
- **Risks**:
  - Shader validation is intentionally shallow (comment notes possible future `libvkd3d-shader` use).
  - Error-string allocation returns heap ownership to caller; leak risk if callers don’t free.
- **Study notes**: Treat this as common infrastructure; nearly every resource object delegates private-data ops here.

## `sources/gaming/wine/dlls/d3d8/d3d8_private.h`
- **Purpose**: Internal API/types/constants for the whole D3D8 module.
- **Important symbols/configuration**:
  - Object models: `struct d3d8`, `struct d3d8_device`, resource wrappers (surface/texture/buffer/swapchain/shaders).
  - Limits: `D3D8_MAX_*` constants, `VS_HIGHESTFIXEDFXF`, handle table definitions.
  - Conversion helpers: format/pool/usage/access/bind/map translators.
  - Shared function declarations for init/destroy paths across compilation units.
- **Dependencies**: `d3d8.h`, `wine/wined3d.h`, Wine utility headers.
- **Integration role**: Central contract ensuring consistent object layout, translation logic, and cross-file linkage.
- **Risks**:
  - Inline conversion helpers encode behavioral policy; subtle changes propagate widely.
  - Bitfields (`sysmem_vb`, `sysmem_ib`, `in_destruction`) drive correctness in draw/reset/destruction flows.
- **Study notes**: Read this before any `.c` file; it explains ownership and backend split design.

## `sources/gaming/wine/dlls/d3d8/device.c`
- **Purpose**: Main implementation of `IDirect3DDevice8` and many D3D8↔WineD3D translation routines.
- **Important symbols/configuration**:
  - Massive vtable `d3d8_device_vtbl` covering creation, state, draw, shaders, reset/present.
  - Format/state translators (`d3dformat_from_wined3dformat`, swap/present conversions, render-state remaps).
  - Handle table (`d3d8_allocate_handle/free/get_object`) for VS/PS/stateblocks.
  - Reset logic: `reset_enum_callback()`, `d3d8_device_Reset()` enforce D3D8 pool/reset rules.
  - Sysmem upload paths: `d3d8_device_upload_sysmem_vertex_buffers`, `_index_buffer`, managed texture upload.
  - Shader/FVF handling: `d3d8_device_get_fvf_declaration()`, shader handle encoding with `VS_HIGHESTFIXEDFXF`.
  - Device parent callbacks (`device_parent_activate`) update lost/not-reset state.
  - `device_init()` creates wined3d device, primary stateblock, implicit swapchain, focus window binding.
- **Dependencies**: Almost all module peers (`surface`, `swapchain`, `shader`, `buffer`, `texture`) plus extensive `wined3d_*` APIs.
- **Integration role**: Operational core: converts D3D8 app calls into backend resource/state/draw execution.
- **Risks**:
  - High complexity around refcounts and destruction ordering (`in_destruction`, parent releases).
  - Reset/device-lost behavior is fragile and compatibility-critical.
  - Sysmem managed paths depend on flags/side effects (`sysmem_vb/sysmem_ib`, `discarded` resets after draw).
  - Numerous “ignored/partially implemented” paths (`FIXME`/`WARN`) may diverge from native edge behavior.
- **Study notes**: Best read in slices:  
  1) `device_init` and lifetime,  
  2) reset/present/resource creation,  
  3) stateblock + handle table,  
  4) draw/upload pipeline,  
  5) shader APIs.

## `sources/gaming/wine/dlls/d3d8/directx.c`
- **Purpose**: Implements `IDirect3D8` object (adapter enumeration, caps/format checks, device creation).
- **Important symbols/configuration**:
  - COM methods in `d3d8_vtbl`.
  - `d3d8_init()` creates `wined3d` with legacy compatibility flags and flattens adapter outputs.
  - Capability/format validation APIs map D3D8 queries to wined3d checks.
  - `d3d8_CreateDevice()` delegates to `device_init()`.
- **Dependencies**: `wined3d_create`, adapter/output query APIs, conversion helpers from `device.c`.
- **Integration role**: Front door for applications before `IDirect3DDevice8` exists.
- **Risks**:
  - Adapter/output flattening means “adapter index” in D3D8 maps to output list, not raw adapter ID.
  - Legacy validation constraints (e.g., fullscreen display format restrictions) can impact compatibility.
- **Study notes**: Pair with `d3d8_main.c` (`Direct3DCreate8`) and `device.c` (`device_init`) for end-to-end object creation flow.

## `sources/gaming/wine/dlls/d3d8/shader.c`
- **Purpose**: Implements D3D8 vertex/pixel shader object initialization/destruction.
- **Important symbols/configuration**:
  - `d3d8_vertex_shader_init()` validates declaration tokens and creates vertex declaration + optional VS bytecode object.
  - `d3d8_pixel_shader_init()` wraps `wined3d_shader_create_ps`.
  - Parent ops callbacks free D3D8 wrappers when wined3d shader is destroyed.
  - Calls `load_local_constants()` after VS creation.
- **Dependencies**: Declaration parser (`parse_token`), declaration init/destroy helpers, wined3d shader APIs.
- **Integration role**: Backend object construction used by device shader APIs and handle table.
- **Risks**:
  - Declaration validation is partial and token-driven; malformed edge cases can be subtle.
  - `usage` for VS is acknowledged but not implemented (`FIXME`).
- **Study notes**: Follow with `device.c` shader handle lifecycle (`Create*Shader`, `Set*Shader`, `Delete*Shader`).

## `sources/gaming/wine/dlls/d3d8/surface.c`
- **Purpose**: Implements `IDirect3DSurface8`, including lock/unlock, descriptor queries, container linkage, and RTV management.
- **Important symbols/configuration**:
  - Vtable `d3d8_surface_vtbl`.
  - `d3d8_surface_create()` ties a subresource parent to wined3d texture subresource.
  - Refcount forwarding to owning texture when `surface->texture` is set.
  - `d3d8_surface_acquire_rendertarget_view()` / release pair manage a cached RTV with temporary surface ref.
- **Dependencies**: `d3d8_resource_*`, wined3d texture/resource map APIs, render-target view APIs.
- **Integration role**: Surface abstraction shared by standalone surfaces, texture levels, and swapchain backbuffers.
- **Risks**:
  - Mixed ownership model (standalone vs texture-owned surfaces) is easy to break.
  - LockRect rectangle validation differs by resource type and mirrors native quirks.
  - RTV lifetime comments indicate non-trivial reactivation scenarios.
- **Study notes**: Crucial for understanding render-target/depth-surface behavior in `device.c` and backbuffer handling in `swapchain.c`.

## `sources/gaming/wine/dlls/d3d8/swapchain.c`
- **Purpose**: Implements `IDirect3DSwapChain8` and swapchain creation helper.
- **Important symbols/configuration**:
  - Vtable `d3d8_swapchain_vtbl` with `Present` and `GetBackBuffer`.
  - `d3d8_swapchain_create()` creates wrapper, backbuffer surfaces, and optional implicit depth-stencil surface parent.
  - `swap_interval` cached in wrapper and used by present.
- **Dependencies**: `wined3d_swapchain_*`, surface creation, parent device state (`device_state` checks).
- **Integration role**: Presentation path used directly by apps and indirectly by `IDirect3DDevice8::Present`.
- **Risks**:
  - Present blocks on device lost/not-reset states from device-parent activation callbacks.
  - Backbuffer retrieval intentionally preserves some native quirks (e.g., not nulling output on certain failures).
- **Study notes**: Read with `device.c` `Present`, `Reset`, and implicit swapchain initialization for full lifecycle.

