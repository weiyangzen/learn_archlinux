## Chunk Notes: `sources/gaming/wine/dlls/ddraw/tests/ddraw4.c` (bytes 524288–786432)

### Purpose
This chunk is a large conformance block for DirectDraw4/Direct3D3 behavior in Wine tests. It validates API semantics against real Windows/driver behavior, including success/failure codes, pixel/depth results, state interactions, and edge-case parameter handling.

### Important symbols / configuration
- Test entry points in this chunk include:
  `test_texcoordindex`, `test_colorkey_precision`, `test_range_colorkey`, `test_shademode`, `test_lockrect_invalid`, `test_yv12_overlay`, `test_offscreen_overlay`, `test_overlay_rect`, `test_blt`, `test_blt_z_alpha`, `test_cross_device_blt`, `test_color_clamping`, `test_getdc`, `test_draw_primitive`, `test_edge_antialiasing_blending`, `test_transform_vertices`, `test_display_mode_surface_pixel_format`, `test_surface_desc_size`, `test_get_surface_from_dc`, `test_ck_operation`, `test_vb_refcount`, `test_compute_sphere_visibility`, `test_texture_stages_limits`, `test_set_render_state`, `test_map_synchronisation`, `test_depth_readback`, `test_clear`, `test_enum_surfaces`, `test_viewport`, `test_find_device`, `test_killfocus`, and start of `test_sysmem_draw`.
- Heavy use of DirectDraw/Direct3D flags and states:
  `DDBLT_*`, `DDLOCK_*`, `DDSCAPS_*`, `DDSD_*`, `DDPF_*`, `DDCKEY_*`, `D3DTSS_*`, `D3DRENDERSTATE_*`, `D3DTRANSFORM_*`, `D3DTRANSFORM_CLIPPED/UNCLIPPED`.
- Behavior annotations:
  `todo_wine`, `broken(...)`, `win_skip(...)`, `skip(...)` capture known Wine gaps and vendor/OS quirks (Nvidia/AMD/WARP/VMware/DWM-era behavior).

### Dependencies
- COM interfaces: `IDirectDraw4`, `IDirectDrawSurface(1/3/4/7)`, `IDirect3D3`, `IDirect3DDevice3`, `IDirect3DViewport3`, `IDirect3DTexture2`, `IDirect3DVertexBuffer`.
- Local test helpers (defined elsewhere in file/suite): `create_window`, `create_device`, `create_ddraw`, `create_viewport`, `destroy_viewport`, `get_surface_color`, `compare_color`, `get_depth_stencil`, vendor detection helpers (`ddraw_is_nvidia`, `ddraw_is_warp`, etc.).
- Win32/GDI and timing APIs: `GetDC`/`ReleaseDC`, `GetObjectType`, `QueryPerformanceCounter`, window focus messaging.

### Integration role
- Acts as regression guardrail for Wine’s `ddraw` + legacy D3D pipeline.
- Encodes many subtle Windows compatibility contracts:
  rectangle validation, color key source/destination semantics by interface version, transform clipping flags, `GetDC` surface-format behavior, overlay/DWM interactions, cross-device blit outcomes, and depth readback precision.
- Provides expected HRESULT and pixel-level outcomes to catch backend changes in blit, rasterization, and state handling.

### Risks / fragility points
- Hardware/driver-sensitive tests are intentionally branchy and can be flaky.
- Some cases mention hangs or severe slowdowns on specific drivers (notably older Nvidia ARGB4444 color-key paths).
- Timing-based synchronization test (`test_map_synchronisation`) is sensitive to runtime speed and buffer size limits.
- Some APIs are tested for crash-prone invalid usage; harness must avoid executing known crash paths except documented safe variants.
- Chunk ends mid-function (`test_sysmem_draw`), so full intent of that test is incomplete in this slice.

### Study notes
- Read this as a compatibility matrix, not just unit tests: many assertions encode “what Windows really does,” including inconsistent legacy behavior.
- The most semantically dense areas are:
  `test_ck_operation` (color key ownership/override rules),
  `test_transform_vertices` (viewport/math/clipping/offscreen bit logic),
  `test_getdc` and `test_surface_desc_size` (ABI/struct-size correctness across interface versions).
- `todo_wine` markers are good starting points for targeted implementation gaps.
