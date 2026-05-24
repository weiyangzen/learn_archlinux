# Research: sources/gaming/wine/dlls/ddraw/tests/ddraw4.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/ddraw/tests/ddraw4.c`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw4.c/chunk-e415e237f4d5-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw4.c/chunk-e415e237f4d5-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw4.c/chunk-e415e237f4d5-00003-of-00004_research.md` |
| 4 | 786432-918809 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw4.c/chunk-e415e237f4d5-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e415e237f4d5-00001-of-00004`

## `sources/gaming/wine/dlls/ddraw/tests/ddraw4.c` (chunk 1/4)

### Purpose
This chunk is a large conformance-test body for Wine’s `ddraw`/`d3d` compatibility layer, focused on reproducing Windows behavior for DirectDraw4 + Direct3D3 edge cases: cooperative level transitions, display mode lifecycle, surface/clipper semantics, viewport/material/light behavior, vertex processing, and COM interface contracts.

### Important symbols and configuration
- Core helpers:
  - `create_ddraw()`, `create_device_ex()`, `create_viewport()`, material constructors, `get_depth_stencil()`.
  - Pixel/math comparators: `compare_float()`, `compare_vec4()`, `compare_color()`.
  - Surface helpers: `get_surface_color()`, `fill_surface()`, `check_rect()`.
- Window/message orchestration:
  - `create_foreground_window()`, foreground thread helpers, `flush_events()`, `pump_messages()`.
  - Message expectation machinery via global `expect_messages`, `focus_test_ddraw`, and `test_proc()`.
- Display mode/state tracking:
  - `save_display_modes()` / `restore_display_modes()`.
  - `registry_mode` global as baseline expected mode.
  - Extensive `SetCooperativeLevel` and `SetDisplayMode` sequencing tests.
- Interface/refcount verification:
  - Generic `test_qi()` harness + `test_surface_qi()` / `test_device_qi()`.
  - `get_refcount()` utility for COM lifetime checks.
- Compatibility guards:
  - `todo_wine`, `broken(...)`, `flaky`, `win_skip` reflect known Windows-version/driver-specific divergence.
  - Vendor checks (`ddraw_is_amd/intel/nvidia/vmware/warp`) used to gate unstable expectations.

### Dependencies
- Headers: `wine/test.h`, `ddrawi.h`, `d3dhal.h`, Win32 APIs.
- COM interfaces heavily used:
  - `IDirectDraw4`, `IDirectDrawSurface(3/4/7)`, `IDirect3D3`, `IDirect3DDevice3`, `IDirect3DViewport3`, `IDirect3DTexture2`, `IDirect3DLight`, `IDirect3DMaterial3`.
- Tight coupling to windowing and display APIs:
  - `CreateWindow*`, message pump functions, `EnumDisplaySettings*`, `ChangeDisplaySettings*`, region/clip APIs.

### Integration role
- Acts as a regression oracle for Wine’s DirectDraw/Direct3D implementation.
- Encodes expected native behavior, including historical quirks, cross-version changes, and GPU-driver anomalies.
- Prevents accidental behavior drift in:
  - fullscreen/exclusive mode transitions,
  - surface lost/restore semantics,
  - clipping/blit rules,
  - lighting/specular pipeline behavior,
  - COM `QueryInterface` and refcount correctness.

### Risks and fragility points
- Global mutable test state (`expect_messages`, `foreground`, `registry_mode`) can create inter-test coupling.
- Display mode mutation is invasive; failures can leave desktop configuration altered without robust cleanup.
- Timing/race sensitivity in focus/message tests (`Sleep`, async windows, event pumping) may cause flaky CI behavior.
- Driver/OS-specific branches (`broken`, `flaky`) can mask regressions if overused.
- 64-bit behavior differences (`is_ddraw64`, missing D3D support in some 64-bit ddraw paths) complicate coverage parity.

### Study notes
- This chunk is primarily infrastructure + broad behavioral suites; it is not production rendering code.
- Major thematic clusters in this partial view:
  - cooperative level and mode restoration (`test_coop_level_*`, `test_window_style`, `test_redundant_mode_set`),
  - surface/clipper/depth/colorkey tests (`test_clipper_blt`, `test_depth_blit`, `test_ck_*`),
  - interface/lifetime tests (`test_*_qi`, viewport object tests),
  - lighting/specular and vertex transform tests (`test_lighting`, `test_specular_lighting`, `test_process_vertices`).
- The chunk ends mid-function (`test_lighting_interface_versions`), so final assertions and file-level test registration are not visible yet.

### Chunk 2: `chunk-e415e237f4d5-00002-of-00004`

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

### Chunk 3: `chunk-e415e237f4d5-00003-of-00004`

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

### Chunk 4: `chunk-e415e237f4d5-00004-of-00004`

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
