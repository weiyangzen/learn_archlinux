# Research: sources/gaming/wine/dlls/d3d9/d3d9_private.h

Source group: `group-018617-e4acb8628281`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/d3d9/Makefile.in`
- **Purpose:** Build manifest for Wine’s `d3d9.dll` module and its import library.
- **Important symbols/configuration:**  
  `MODULE = d3d9.dll`, `IMPORTLIB = d3d9`, `IMPORTS = dxguid uuid wined3d`, version metadata, and source file list driving compilation units.
- **Dependencies:** Hard link-time dependency on `wined3d` plus GUID/UUID libs.
- **Integration role:** Defines the composition boundary of the D3D9 implementation layer (resource, device, shader, swapchain, etc. files compiled into one DLL).
- **Risks:** Build/source list drift can silently omit new implementation files or keep stale ones.
- **Study notes:** Use as the first index for subsystem scope and to map runtime behavior back to translation units.

### FILE: `sources/gaming/wine/dlls/d3d9/buffer.c`
- **Purpose:** COM wrappers for `IDirect3DVertexBuffer9` and `IDirect3DIndexBuffer9`, including lifetime, lock/unlock, descriptors, and private data.
- **Important symbols/configuration:**  
  `vertexbuffer_init()`, `indexbuffer_init()`, `d3d9_*buffer_vtbl`, `draw_buffer` (vertex sysmem upload path), `sysmem` (index buffer flag), `wined3dmapflags_from_d3dmapflags()`, pool/usage validation.
- **Dependencies:** `d3d9_private.h` resource helpers, `wined3d_buffer_*`, `wined3d_resource_*`, device refcounting via `IDirect3DDevice9Ex_AddRef/Release`.
- **Integration role:** Adapts D3D9 buffer semantics to wined3d resource model, including managed/system-memory behavior and GPU fallback buffers.
- **Risks:**  
  Lock path does not visibly guard with `wined3d_mutex` here (relies on callee/thread model); misuse could be subtle.  
  Complex dual-buffer vertex path (`wined3d_buffer` + `draw_buffer`) increases lifetime/order sensitivity.  
  Validation differences vs native around flags/pool edge cases are possible.
- **Study notes:** Track how `draw_buffer` and `sysmem` are later consumed in draw paths (`device.c`) to understand upload behavior.

### FILE: `sources/gaming/wine/dlls/d3d9/d3d9.spec`
- **Purpose:** Export table specification for `d3d9.dll`.
- **Important symbols/configuration:** Exports include `Direct3DCreate9`, `Direct3DCreate9Ex`, `Direct3DCreate9On12`, PERF APIs, shader validator creation, and some declared stubs (`PSGPError`, `PSGPSampleTexture`).
- **Dependencies:** ABI contract with Wine loader and Windows applications expecting exact entry points/calling conventions.
- **Integration role:** Public API surface declaration that maps into implementations in `d3d9_main.c` and related files.
- **Risks:** ABI mismatch here breaks app compatibility even if C implementations are correct.
- **Study notes:** Cross-check each export against implementation status (`stub`, partial, full) for compatibility profiling.

### FILE: `sources/gaming/wine/dlls/d3d9/d3d9_main.c`
- **Purpose:** DLL-level entry implementations for D3D9 object creation, shader validator stub, D3DPERF stubs, and shared resource-private-data helpers.
- **Important symbols/configuration:**  
  `Direct3DCreate9*()` family, `Direct3DShaderValidatorCreate9()` stub object, `D3DPERF_event_level`, `d3d9_resource_*` private store helpers.
- **Dependencies:** `d3d9_init()` from `directx.c`, wined3d private store APIs, COM conventions.
- **Integration role:** Front door from exported functions into internal object model; centralizes private-data behavior reused by resources like buffers/surfaces/textures.
- **Risks:**  
  Several APIs are intentionally stubbed and may satisfy only presence, not behavior.  
  Shader validator lifetime is fake (`AddRef`/`Release` constants), potentially surprising if callers expect real ownership.
- **Study notes:** Private-data helpers are critical for spec behavior (`D3DERR_NOTFOUND`, `D3DERR_MOREDATA`, `IUnknown` AddRef semantics).

### FILE: `sources/gaming/wine/dlls/d3d9/d3d9_private.h`
- **Purpose:** Core private header defining constants, object structs, helper conversions, and function contracts across the D3D9 subsystem.
- **Important symbols/configuration:**  
  Structs: `d3d9`, `d3d9_device`, `d3d9_resource`, buffers/textures/surfaces/query/stateblock/shader wrappers.  
  Limits: `D3D9_MAX_VERTEX_SHADER_CONSTANTF`, `D3D9_MAX_TEXTURE_UNITS`, `D3D9_MAX_STREAMS`.  
  Helpers: pool/usage/access/bind conversion inline functions.
- **Dependencies:** Public headers (`d3d9.h`, `d3d9on12.h`) and `wine/wined3d.h`.
- **Integration role:** Defines the translation contract between D3D9 COM-facing layer and wined3d backend representation.
- **Risks:** Inline conversion helpers encode behavioral policy; mistakes here propagate everywhere (resource access, map rights, usage flags, pool mapping).
- **Study notes:** This file is the best “schema” for ownership and per-object relationships before reading implementation details.

### FILE: `sources/gaming/wine/dlls/d3d9/device.c`
- **Purpose:** Main `IDirect3DDevice9`/`IDirect3DDevice9Ex` implementation: state management, resource creation, draw calls, reset/present lifecycle, and many D3D9Ex extensions.
- **Important symbols/configuration:**  
  `d3d9_device_vtbl`, `device_init()`, `d3d9_device_reset()`, `reset_enum_callback()`, `d3d9_wined3d_device_parent_ops`, `d3d9on12_vtbl`.  
  State/upload machinery: `sysmem_vb`, `sysmem_ib`, streaming buffers, `auto_mipmaps`, FVF declaration cache (`device_get_fvf_declaration()`), `wined3d_mutex_lock()` around backend calls.
- **Dependencies:** Heavy dependency on wined3d device/context/stateblock/swapchain/query/texture APIs; ties into buffer/texture/surface/shader/query modules.
- **Integration role:** Central orchestration layer translating high-level D3D9 semantics into backend operations and synchronization. It is the dominant compatibility surface for games.
- **Risks:**  
  Very large and stateful; reset/present/resource lifetime interactions are high-risk for regressions.  
  Many APIs are stubbed or partially implemented (`On12` methods, residency, vblank, some Ex paths).  
  System-memory shadow/upload paths are complex and sensitive to declaration/stream/index format correctness.  
  Special-case compatibility hooks (e.g., i386 overlay marker, `RESZ` path) can be fragile.
- **Study notes:**  
  Start from lifecycle: `CreateDevice` -> stateblock/swapchain init -> draw path -> `Reset`/`Present`.  
  Then trace resource classes (VB/IB/texture/surface) into draw upload helpers and auto-mipmap flow.

### FILE: `sources/gaming/wine/dlls/d3d9/directx.c`
- **Purpose:** `IDirect3D9`/`IDirect3D9Ex` implementation, adapter/output enumeration, capability checks, and device creation entrypoint (`device_init()` bridge).
- **Important symbols/configuration:**  
  `d3d9_vtbl`, `d3d9_init()`, output flattening (`wined3d_outputs` array), `CheckDeviceFormat*` family, mode enumeration filters (mostly `X8R8G8B8` / `R5G6B5`), `WINED3D_*` creation flags.
- **Dependencies:** `device_init()` in `device.c`, wined3d adapter/output/caps/query APIs, format conversion helpers.
- **Integration role:** Represents the adapter-facing policy layer and validation gate before device/resource operations begin.
- **Risks:**  
  Format/mode filtering may diverge from native edge behavior.  
  Flattened adapter-output mapping must stay consistent with group semantics used in caps and device creation.
- **Study notes:** Read together with `d3d9_caps_from_wined3dcaps()` in `device.c`; capability shaping is split across both files.

### FILE: `sources/gaming/wine/dlls/d3d9/query.c`
- **Purpose:** `IDirect3DQuery9` wrapper over wined3d query objects.
- **Important symbols/configuration:**  
  `query_init()`, `d3d9_query_vtbl`, type conversion helpers, special `GetData()` handling for `TIMESTAMPDISJOINT`, compatibility fallback when backend returns `D3DERR_INVALIDCALL`.
- **Dependencies:** `wined3d_query_create/issue/get_data/get_data_size`, parent device lifetime.
- **Integration role:** Connects app-visible query API to backend timing/occlusion/statistics machinery with D3D9-specific data-shape quirks.
- **Risks:**  
  `GetData()` deliberately rewrites some backend failures to `S_OK` with pattern-filled output for compatibility; easy area for behavior mismatches.  
  Query type validation includes undocumented type handling (`0x16`) but may still differ from native apps’ expectations.
- **Study notes:** Compare query result semantics per type (`OCCLUSION`, `TIMESTAMPDISJOINT`, others) when debugging game-specific query issues.

