# Research: sources/gaming/wine/dlls/d3d9/vertexdeclaration.c

Source group: `group-018618-7407f4693e27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3d9/shader.c`
- **Purpose:** Implements COM wrappers for `IDirect3DVertexShader9` and `IDirect3DPixelShader9`, bridging D3D9 shader objects to `wined3d_shader`.
- **Important symbols/config:** `vertexshader_init()`, `pixelshader_init()`, `d3d9_*shader_vtbl`, `unsafe_impl_from_*()`, `wined3d_shader_create_vs/ps()`, `wined3d_shader_get_byte_code()`.
- **Dependencies:** `d3d9_private.h`, Wine COM helpers (`CONTAINING_RECORD`, `IsEqualGUID`), `IDirect3DDevice9Ex` lifetime management, wined3d mutex and shader APIs.
- **Integration role:** Device creates these wrappers; wrapper owns/forwards shader bytecode queries and keeps parent device alive while shader is referenced.
- **Risks:** Reference transitions at `refcount==1` are critical; wrong ordering could destroy device too early (code intentionally releases device last). `unsafe_impl_from_*` only warns on vtable mismatch, so callers must still be disciplined.
- **Study notes:** This file is a clean template for Wine D3D9 object wrappers: QI/AddRef/Release/GetDevice/GetFunction + wined3d parent callback (`free(parent)`).

## `sources/gaming/wine/dlls/d3d9/stateblock.c`
- **Purpose:** Implements `IDirect3DStateBlock9` capture/apply behavior over a `wined3d_stateblock`.
- **Important symbols/config:** `d3d9_stateblock_Capture()`, `d3d9_stateblock_Apply()`, `stateblock_init()`, `device->recording` guard, recomputation of `device->sysmem_vb`, `sysmem_ib`, `auto_mipmaps`.
- **Dependencies:** `wined3d_stateblock_create/capture/apply/decref`, device state (`device->state`, `stateblock_state`), D3D9 constants (`D3D9_MAX_STREAMS`, `D3D9_MAX_TEXTURE_UNITS`, `D3DUSAGE_AUTOGENMIPMAP`).
- **Integration role:** Serves as state snapshot/restore mechanism around the active device state; after apply, it synchronizes higher-level d3d9 bookkeeping flags from low-level state.
- **Risks:** Capture/apply during recording returns `D3DERR_INVALIDCALL`; callers depending on permissive behavior will break. Bookkeeping loops are easy regression points when stream/texture state layouts change.
- **Study notes:** `Apply()` does more than pass-through: it repairs derived flags used elsewhere in the pipeline.

## `sources/gaming/wine/dlls/d3d9/surface.c`
- **Purpose:** Implements `IDirect3DSurface9`, including lock/unlock, GDI DC access, container linkage, and render-target-view coupling.
- **Important symbols/config:** `d3d9_surface_create()`, `d3d9_surface_LockRect()/UnlockRect()`, `d3d9_surface_GetDC()/ReleaseDC()`, `d3d9_surface_acquire_rendertarget_view()`, `view_wined3d_object_destroyed()`.
- **Dependencies:** Shared texture ownership (`surface->texture`), optional swapchain/device parents, `d3d9_resource_*` private-data helpers, wined3d texture/resource/view APIs, list tracking via `rtv_entry`.
- **Integration role:** Acts as subresource wrapper for textures/backbuffers/depth surfaces; mediates between D3D9 surface semantics and wined3d subresource/view lifetimes.
- **Risks:** Dual ownership path (standalone surface vs texture-owned surface) makes refcount handling subtle; comments highlight resurrection-sensitive RTV pointer handling. Unlock behavior maps `WINEDDERR_NOTLOCKED` differently for texture vs non-texture surfaces.
- **Study notes:** Important lifetime invariant: releasing texture may free the d3d9 surface object; code avoids post-release dereference.

## `sources/gaming/wine/dlls/d3d9/swapchain.c`
- **Purpose:** Implements `IDirect3DSwapChain9`/`9Ex` wrapper and creation path for backbuffer/depth surfaces.
- **Important symbols/config:** `d3d9_swapchain_Present()`, `d3d9_swapchain_GetBackBuffer()`, `d3d9_swapchain_GetDisplayModeEx()`, `swapchain_init()`, `d3d9_swapchain_create()`, swap interval conversion helper.
- **Dependencies:** `wined3d_swapchain_*`, device state (`device_state`, `d3d_parent->extended`), `d3d9_surface_create()` for wrapping backbuffers and implicit DSV.
- **Integration role:** Central presentation path; enforces D3D9 vs D3D9Ex device-lost/occluded return behavior and exposes swapchain-owned surfaces to upper layers.
- **Risks:** `dirty_region` is ignored (`FIXME`), and `GetLastPresentCount` / `GetPresentStatistics` are stubs returning zeroed data; apps relying on full Ex telemetry may misbehave. QI for `IDirect3DSwapChain9Ex` depends on creating D3D interface mode, not device alone.
- **Study notes:** `GetBackBuffer()` intentionally leaves output pointer untouched on failure (native-compat quirk).

## `sources/gaming/wine/dlls/d3d9/texture.c`
- **Purpose:** Implements 2D/cube/3D `IDirect3D*Texture9` COM APIs plus shared texture initialization, lifetime, dirty-region, and autogen-mipmap logic.
- **Important symbols/config:** `d3d9_texture_init()`, `d3d9_texture_incref()/decref()`, `d3d9_texture_gen_auto_mipmap()`, `d3d9_texture_flag_auto_gen_mipmap()`, per-type vtables and init functions.
- **Dependencies:** wined3d texture/resource/stateblock/device-context APIs, D3D pool/usage conversion helpers, managed-texture dual-resource model (`wined3d_texture` + `draw_texture`), surface/volume subresource parents.
- **Integration role:** Core resource bridge for most texture operations; enforces D3D9 constraints while translating to wined3d creation flags, access, bind flags, and mip behavior.
- **Risks:** Complex policy matrix (pool, usage, autogen, Ex vs non-Ex) is error-prone; several paths deliberately diverge (e.g., 3D textures reject autogen, managed forbidden on D3D9Ex). Potential typo-level warning text (autogen path mentions WRITEONLY) suggests maintenance sharp edges.
- **Study notes:** Managed textures are modeled as sysmem + GPU draw texture pair; autogen dirty flag is set by surface writes and consumed on explicit generate/preload flows.

## `sources/gaming/wine/dlls/d3d9/vertexdeclaration.c`
- **Purpose:** Implements `IDirect3DVertexDeclaration9`, FVF-to-declaration conversion, and translation to `wined3d_vertex_element`.
- **Important symbols/config:** `d3d_dtype_lookup[]`, `vdecl_convert_fvf()`, `convert_to_wined3d_declaration()`, `vertexdeclaration_init()`, `stream_map`.
- **Dependencies:** D3D9 declaration/FVF constants and semantics, wined3d declaration creation, device lifetime management.
- **Integration role:** Converts legacy FVF and explicit D3D9 vertex element layouts into backend-consumable format metadata and stream usage mask.
- **Risks:** FVF parsing has many branches and implicit assumptions; invalid/unterminated declarations can fail (`count==128` guard). `stream_map` uses bit shifts by stream index, so correctness depends on valid stream bounds upstream.
- **Study notes:** Stored `declaration->elements` includes END marker (`element_count = backend_count + 1`), which matches D3D caller expectations for `GetDeclaration()`.

## `sources/gaming/wine/dlls/d3d9/volume.c`
- **Purpose:** Implements `IDirect3DVolume9` wrapper for volume subresources of 3D textures.
- **Important symbols/config:** `volume_init()`, `d3d9_volume_LockBox()/UnlockBox()`, `d3d9_volume_GetDesc()`, forwarding `AddRef/Release/GetDevice` to parent texture.
- **Dependencies:** Parent `d3d9_texture`, `d3d9_resource_*` private-data infrastructure, wined3d subresource map/unmap/desc APIs.
- **Integration role:** Lightweight subresource façade so volume levels can be accessed with D3D9 volume semantics while parent texture controls ownership.
- **Risks:** Since refcount is texture-forwarded, misuse assumptions about independent volume lifetime can cause surprises. Lock/unlock maps backend `E_INVALIDARG`/`WINEDDERR_NOTLOCKED` to D3D9 errors; behavior compatibility depends on these mappings.
- **Study notes:** `volume_init()` sets `resource.refcount = 0`, reinforcing that volume objects are not standalone-owned; they live under texture ownership.

