# Research: sources/gaming/wine/dlls/d3d8/vertexdeclaration.c

Source group: `group-018614-6d1408aa8b1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/d3d8/texture.c`

- **Purpose**: Implements D3D8 texture COM objects for 2D, cube, and volume textures (`IDirect3DTexture8`, `IDirect3DCubeTexture8`, `IDirect3DVolumeTexture8`) on top of WineD3D textures, including lifetime, mip/level access, lock/unlock, dirty tracking, and creation/init paths.
- **Important symbols / configuration**:
  - Shared lifetime helpers: `d3d8_texture_incref()`, `d3d8_texture_decref()`, `d3d8_texture_preload()`.
  - Validation bridge: `unsafe_impl_from_IDirect3DBaseTexture8()` checks vtable identity and returns `NULL` for invalid app pointers (compat behavior noted for Fishdom 2).
  - Managed pool split model in `d3d8_texture_init()`:
    - `texture->wined3d_texture` = sysmem copy (CPU mappable),
    - `texture->draw_texture` = GPU draw copy,
    - sync via `wined3d_device_update_texture()` in preload.
  - Pool/usage constraints:
    - Auto-mip level_count when 0 via `wined3d_log2i(max(...))+1`.
    - `D3DUSAGE_WRITEONLY` rejected for all texture types.
    - 3D textures reject `D3DUSAGE_RENDERTARGET | D3DUSAGE_DEPTHSTENCIL`.
    - `D3DPOOL_SYSTEMMEM`/`MANAGED` set `WINED3D_TEXTURE_CREATE_RECORD_DIRTY_REGIONS`.
- **Dependencies**:
  - Heavy WineD3D calls (`wined3d_texture_*`, `wined3d_resource_*`, `wined3d_stateblock_set_texture_lod`, `wined3d_texture_add_dirty_region`).
  - D3D8 resource helpers (`d3d8_resource_*`) for private data and cleanup.
  - Format/usage/pool conversion helpers (`d3dformat_from_wined3dformat`, `wined3d_usage_from_d3d`, etc.).
  - Threading via `wined3d_mutex_lock/unlock`.
- **Integration role**: Core adapter between D3D8 API contracts and WineD3D resource model; central for texture creation semantics, COM identity behavior, and data path for app-side texture updates.
- **Risks / edge cases**:
  - Cube subresource indexing (`level_count * face + level`) depends on correct face enum/range handling.
  - Mixed managed-texture dual-object lifetime is delicate (sysmem/draw refcount ordering).
  - `unsafe_impl...` intentionally tolerates bad pointers; misuse can propagate `NULL` paths if callers are lax.
  - Lock/unlock methods delegate to subresource parent objects; incorrect parent wiring would surface as `D3DERR_INVALIDCALL`.
- **Study notes**:
  - Compare how `draw_texture` vs `wined3d_texture` are chosen (`d3d8_texture_get_draw_texture()`) across priority/LOD/preload.
  - Trace `rtv_list` ownership and where surfaces attach/detach to understand render-target view refcount balancing.
  - Cross-check init flags with D3D8 managed resource semantics docs/tests.

---

### `sources/gaming/wine/dlls/d3d8/vertexdeclaration.c`

- **Purpose**: Parses D3D8 vertex shader declaration tokens and builds WineD3D vertex declarations, including optional embedded local constant loading.
- **Important symbols / configuration**:
  - Token inspection/parsing: `parse_token()` (handles stream, streamdata, tessellator, constmem, ext, end).
  - Constant upload: `load_local_constants()` finds `D3DVSD_TOKEN_CONSTMEM` and calls `wined3d_shader_set_local_constants_float()`.
  - Conversion tables:
    - `wined3d_type_sizes[]` (byte stride increments),
    - `wined3d_format_lookup[]` (D3D8 decl type -> WineD3D format),
    - `wined3d_usage_lookup[]` (D3D8 register -> usage/usage_idx).
  - Main converter: `convert_to_wined3d_declaration()` builds up to 127 elements, tracks per-stream bitmask via `stream_map`.
  - Init entry points: `d3d8_vertex_declaration_init()` (token-based) and `_init_fvf()` (FVF-based).
- **Dependencies**:
  - D3D8 token macros/enums (`D3DVSD_*`, `D3DVSDE_*`, `D3DVSDT_*`).
  - WineD3D declaration/shader APIs (`wined3d_vertex_declaration_create*`, `wined3d_shader_set_local_constants_float`).
  - Standard allocation/copy (`calloc`, `malloc`, `memcpy`, `free`).
- **Integration role**: Translation layer enabling legacy D3D8 vertex declarations/FVF to run through WineD3D’s modernized declaration pipeline; also preserves shader-handle-associated declaration state in d3d8 runtime objects.
- **Risks / edge cases**:
  - Fixed `calloc(128, ...)` is a hard cap; excessive/invalid token streams are truncated with error logging.
  - Table indexing assumes token `type` and `reg` are valid ranges; malformed declarations could OOB if upstream validation misses cases.
  - `E_INVALIDARG` from WineD3D is remapped to `E_FAIL` to mimic D3D8 behavior; useful for compatibility but can hide root-cause detail.
  - `parse_token()` logs unknown tokens but still advances by default `tokenlen=1`, potentially weak against corrupted streams.
- **Study notes**:
  - Verify token validation guarantees in caller paths to confirm OOB safety assumptions.
  - Check how `stream_map` is consumed in draw/setup paths for multi-stream correctness.
  - Compare token-based declaration vs `FVF` path behavior for mixed fixed-function/shader-era titles.

---

### `sources/gaming/wine/dlls/d3d8/volume.c`

- **Purpose**: Implements `IDirect3DVolume8` subresource object behavior for volume textures (query, container, desc, lock/unlock, private data), with lifetime mostly forwarded to parent texture.
- **Important symbols / configuration**:
  - COM forwarding:
    - `AddRef/Release` forward to `IDirect3DBaseTexture8` of owning texture.
    - `GetDevice` and `GetContainer` also delegate to parent texture interfaces.
  - Resource metadata path: `d3d8_volume_GetDesc()` maps WineD3D subresource description into `D3DVOLUME_DESC`.
  - Mapping APIs:
    - `d3d8_volume_LockBox()` uses `wined3d_resource_map(..., sub_resource_idx, ..., wined3dmapflags_from_d3dmapflags())`.
    - `UnlockBox()` translates `WINEDDERR_NOTLOCKED` to `D3DERR_INVALIDCALL`.
  - Init hook: `volume_init()` wires vtable/resource state, stores `sub_resource_idx`, and returns parent ops for WineD3D destruction callback.
- **Dependencies**:
  - Parent texture object (`volume->texture`) and WineD3D texture/subresource APIs.
  - Shared d3d8 resource private-data helpers (`d3d8_resource_*`).
  - Lifetime callback plumbing via `wined3d_parent_ops`.
- **Integration role**: Acts as per-mip/per-slice view object exposed to D3D8 apps while sharing true ownership with texture object; necessary for subresource-level lock/edit flows in volume textures.
- **Risks / edge cases**:
  - Lifetime relies on texture ownership; incorrect texture pointer or parent destruction ordering would invalidate forwarding paths.
  - `GetDesc()` does not check HRESULT from `wined3d_texture_get_sub_resource_desc()` before populating output.
  - `resource.refcount = 0` in `volume_init()` is intentional (forwarded refcount model), but easy to misread during maintenance.
- **Study notes**:
  - Review where `volume_init()` is called to confirm `sub_resource_idx` mapping for mip chains.
  - Compare with surface object implementation for consistency of forwarding vs standalone refcount behavior.
  - Audit lock flag translations for D3D8 compatibility nuances (`READONLY`, `DISCARD`, etc.).

