## `sources/gaming/wine/dlls/ddraw/tests/ddraw2.c` (CHUNK `chunk-7f0e238ca6db-00002-of-00004`)

### Purpose
This chunk is a dense conformance/regression block for DirectDraw/Direct3D (DDraw2-era COM interfaces), validating Windows behavior across:
- surface descriptor mutation (`SetSurfaceDesc`, `Lock`, `GetSurfaceDesc`)
- palette attachment/propagation rules
- blit/colorfill/depthfill/ROP semantics
- mipmap/attachment topology
- cooperative level transitions and surface-loss behavior
- overlay behavior (YUV/YV12/UYVY, rect/visibility rules)
- D3D fixed-function lighting/material/shading behavior

### Important symbols / configuration
- Core test functions in this chunk:
  - `test_set_surface_desc`, `test_user_memory_getdc`, `test_sysmem_overlay`
  - `test_primary_palette`, `test_surface_attachment`, `test_pixel_format`
  - `test_create_surface_pitch`, `test_mipmap`, `test_palette_complex`, `test_p8_blit`
  - `test_material`, `test_lighting`, `test_specular_lighting`
  - `test_palette_gdi`, `test_palette_alpha`, `test_lost_device`, `test_surface_desc_lock`
  - `test_texturemapblend`, `test_viewport_clear_rect`, `test_color_fill`
  - `test_colorkey_precision`, `test_range_colorkey`, `test_shademode`
  - `test_lockrect_invalid`, `test_yv12_overlay`, `test_offscreen_overlay`, `test_overlay_rect`
  - `test_blt`, `test_blt_z_alpha`, `test_cross_device_blt`, start of `test_getdc`
- Helper/infra patterns:
  - `ok`, `skip`, `todo_wine`, `broken` for expected divergence
  - helper creators (`create_window`, `create_ddraw`, `create_device`, viewport/material/light helpers)
  - pixel probes (`get_surface_color`, `compare_color`)
- Key constants/caps repeatedly validated:
  - `DDSCAPS_*`, `DDSD_*`, `DDPF_*`, `DDBLT_*`, `DDCKEY_*`, `DDOVER_*`
  - `D3DRENDERSTATE_*`, `D3DLIGHTSTATE_*`, `D3DTBLEND_*`, `D3DSHADE_*`

### Dependencies
- COM interfaces: `IDirectDraw2`, `IDirectDrawSurface(2/3/4/7)`, `IDirectDrawPalette`, `IDirectDrawClipper`
- D3D legacy interfaces: `IDirect3D2`, `IDirect3DDevice2`, `IDirect3DViewport2`, `IDirect3DMaterial2`, `IDirect3DLight`, `IDirect3DTexture2`
- Win32/GDI/GL glue: DC operations, `GetDIBColorTable`, `SetPixelFormat`, `ChoosePixelFormat`, `BitBlt`, window focus APIs
- Runtime/driver environment checks: WARP, VMware, Nvidia, AMD, DWM composition state

### Integration role
This chunk acts as behavior-spec coverage for Wine’s DDraw/D3D compatibility layer, especially where native Windows behavior is quirky or driver-dependent. It codifies error precedence, state transitions, and edge cases that real games depend on (palette rules, lost surfaces, colorkey precision, pitch rules, overlay constraints).

### Risks / fragility hotspots
- High vendor variance (explicitly documented via `broken()`/`todo_wine`).
- Environment-sensitive tests: fullscreen/exclusive mode, focus switching, 8bpp mode, DWM enabled state.
- VM/soft renderer divergence (WARP/VMware) can mask or invert expected outcomes.
- Some APIs noted as crash-prone on Windows in disabled branches (`if (0)` blocks).
- Legacy format paths (P8, YUV, DXT1, ARGB4444 colorkeying) are particularly unstable.

### Study notes
- `SetSurfaceDesc` rules are strict and non-obvious: allowed fields depend on `DDSD_LPSURFACE`, caps/surface type, and alignment constraints.
- Palette behavior differs by surface role (primary vs offscreen vs mip levels), and DC palette snapshots are not always live-updated.
- Surface loss semantics are tightly tied to cooperative-level and foreground ownership transitions.
- Blit validation here is extensive: rectangle validity, unsupported flag combinations, fill vs ROP vs depthfill behavior, cross-device restrictions.
- Lighting/material tests provide concrete expected pixel outputs for fixed-function pipelines, including specular and transform edge cases.
