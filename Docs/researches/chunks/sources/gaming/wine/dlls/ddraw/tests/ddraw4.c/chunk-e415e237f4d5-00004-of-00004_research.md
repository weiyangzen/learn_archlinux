## `sources/gaming/wine/dlls/ddraw/tests/ddraw4.c` (chunk `e415e237f4d5-00004-of-00004`)

### Purpose
This tail chunk is a dense conformance/stability suite for DirectDraw4 + Direct3D3 behavior in Wine vs native Windows. It focuses on edge-case semantics: caps reporting, format conversion, clipper lifetime/validation, fullscreen/cooperative-level effects, multi-device isolation, rasterization fill rules, and YUV/RGB blits.

### Important symbols and configuration
- Test entrypoints in this chunk:
  - `test_gdi_surface`, `test_alphatest`, `test_clipper_refcount`, `test_caps`, `test_d32_support`
  - `test_surface_format_conversion_alpha`, `test_cursor_clipping`, `test_window_position`, `test_get_display_mode`
  - `test_texture_wrong_caps`, `test_filling_convention`, `test_enum_devices`, `test_multiple_devices`
  - `test_vb_desc`, `test_d3d_state_reset`, `test_sysmem_x_channel`, `test_yuv_blit`, `test_blit_to_self`, `test_clipper_in_exclusive_fullscreen`
- Key helper structs/callbacks:
  - `find_different_mode_param`, `find_different_mode_callback`
  - `test_enum_devices_caps_callback`
- Core API surface:
  - `IDirectDraw4`, `IDirectDrawSurface4`, `IDirect3D3`, `IDirect3DDevice3`, `IDirect3DViewport3`, `IDirectDrawClipper`, `IDirect3DTexture2`
- Notable configuration flags/constants:
  - Cooperative levels: `DDSCL_NORMAL`, `DDSCL_EXCLUSIVE | DDSCL_FULLSCREEN`
  - Surface caps: `DDSCAPS_PRIMARYSURFACE`, `DDSCAPS_TEXTURE`, `DDSCAPS_ZBUFFER`, `DDSCAPS_SYSTEMMEMORY`, `DDSCAPS_VIDEOMEMORY`
  - Pixel formats: RGB(A), 16-bit variants, FOURCC (`DXT1/2/3`, `UYVY`, `YUY2`, `YV12`, `NV12`)
  - Render states: alpha test, z-enable, lighting, texture stage ops
- Compatibility annotations:
  - Heavy use of `todo_wine`, `broken(...)`, and conditional skips for vendor/driver differences.

### Dependencies
- Internal test harness helpers (defined elsewhere in file): `create_window`, `create_ddraw`, `create_device(_ex)`, `create_viewport`, `destroy_viewport`, `get_surface_color`, `compare_color`, `fill_surface`, `get_depth_stencil`, etc.
- Win32 APIs: display mode enumeration/switching, monitor enumeration, cursor clipping, window activation/positioning.
- Winetest framework macros: `ok`, `skip`, `win_skip`, `trace`, `winetest_push_context/pop_context`, `todo_wine`.

### Integration role
- This chunk closes the file and includes `START_TEST(ddraw4)` invocation order.
- Acts as high-value regression coverage for behavior that often diverges across:
  - hardware vs software devices,
  - system-memory vs video-memory surfaces,
  - old/new Windows versions,
  - GPU vendor drivers.
- Provides expected behavior contracts that wined3d/ddraw implementation layers must satisfy (or mark as `todo_wine`).

### Risks and fragility points
- Highly environment-sensitive:
  - display mode / refresh-rate availability,
  - multi-monitor geometry,
  - fullscreen focus and window manager interactions,
  - driver-specific conversions (notably DXT and some RGB<->A paths).
- Intentional invalid-pointer/refcount stress (`test_clipper_refcount`) can expose heap corruption; parts are disabled for safety in comments.
- Some tests tolerate multiple outcomes (`broken`, `todo_wine`), so “pass” semantics are nuanced and can hide regressions if expectations are misclassified.
- Fullscreen/cooperative-level tests may be flaky in CI/headless/virtualized setups.

### Study notes
- Good anchors for deeper debugging:
  - Caps correctness: `test_caps`, `test_enum_devices_caps_callback`
  - Format conversion correctness: `test_surface_format_conversion_alpha`, `test_yuv_blit`
  - State isolation and reset behavior: `test_multiple_devices`, `test_d3d_state_reset`
  - Rasterization edge rules: `test_filling_convention`
- To fully interpret outcomes, cross-read earlier chunks for helper implementations and global state (`registry_mode`, `foreground`, device-type detection helpers).
