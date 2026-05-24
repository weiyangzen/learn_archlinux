## `sources/gaming/wine/dlls/ddraw/tests/ddraw4.c` (chunk 2/4)

### Purpose
This chunk is a large conformance block for DirectDraw4/Direct3D3 behavior, focusing on surface creation semantics, cooperative-level transitions, palette/DC interactions, flipping/loss recovery, legacy texture blending, and format-specific edge cases. It codifies native Windows behavior (including driver quirks) as Wine test expectations.

### Important symbols / configuration
- `activateapp_testdata`, `activateapp_test_proc()`, `test_coop_level_activateapp()`  
  Tests `WM_ACTIVATEAPP` behavior and recursive `SetCooperativeLevel()` calls.
- `SUPPORT_DXT*`, `SUPPORT_YUY2`, `SUPPORT_UYVY`, `test_block_formats_creation_cb()`  
  Tracks FourCC/texture-format support discovered via enum APIs.
- `reset_ddsd()`  
  Utility to normalize `DDSURFACEDESC2` init.
- Large table-driven tests (`tests[]`, `test_data[]`, `rops[]`, etc.)  
  Encode expected HRESULTs/caps/outputs for many permutations.
- Extensive use of Wine harness macros: `ok`, `skip`, `win_skip`, `todo_wine`, `broken`.

### Dependencies
- Internal test helpers (defined elsewhere in file/suite): `create_window`, `create_ddraw`, `create_device`, `create_viewport`, `destroy_*`, `get_surface_color`, `fill_surface`, `enum_z_fmt`, `ddraw_is_intel`, `ddraw_is_warp`, etc.
- COM APIs: `IDirectDraw4`, `IDirectDrawSurface4`, `IDirect3D3`, `IDirect3DDevice3`, `IDirect3DTexture2`, `IDirect3DMaterial3`, `IDirect3DViewport3`, `IDirectDrawPalette`, `IDirectDrawClipper`.
- Win32/GDI APIs: window class/proc, `SetForegroundWindow`, `GetDC`/`ReleaseDC`, `GetPixelFormat`/`SetPixelFormat`, `BitBlt`, `GetDIBColorTable`, etc.

### Integration role
This chunk is the behavioral contract layer for Wine’s `ddraw`/`d3d` compatibility:
- Verifies capability normalization and error precedence.
- Distinguishes system-memory vs video-memory semantics.
- Captures palette and DC behavior in both normal and exclusive fullscreen modes.
- Exercises lost-surface / restore workflows and attachment graphs.
- Validates legacy D3D state interactions (`D3DRENDERSTATE_TEXTUREMAPBLEND` vs texture stage state).

### Risks / fragility points
- Highly driver/OS-dependent paths; many guarded expectations (`broken`, `todo_wine`).
- Known unstable cases called out in comments (e.g., Radeon intermittent `DDERR_SURFACELOST`, Intel flippable-texture BSoD risk).
- Some tests intentionally skipped based on caps, so regressions can hide on limited hardware.
- Recursive cooperative-level tests show persistent state side effects requiring explicit recovery steps.

### Study notes
- Major covered areas in this chunk:  
  `test_texturemanage`, `test_block_formats_creation`, `test_unsupported_formats`, `test_rt_caps`, `test_primary_caps`, `test_surface_lock`, `test_surface_discard`, `test_flip`, `test_set_surface_desc`, `test_user_memory_getdc`, `test_primary_palette`, `test_surface_attachment`, `test_private_data`, `test_pixel_format`, `test_create_surface_pitch`, `test_mipmap`, `test_palette_complex`, `test_p8_blit`, `test_material`, `test_palette_gdi`, `test_palette_alpha`, `test_vb_writeonly`, `test_lost_device`, `test_surface_desc_lock`, `test_texturemapblend`, `test_signed_formats`, and start of `test_color_fill`.
- Chunk ends mid-`test_color_fill`; final assertions/cleanup for that function are in later chunks.
