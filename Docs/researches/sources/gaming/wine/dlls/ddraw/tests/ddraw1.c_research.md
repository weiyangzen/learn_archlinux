# Research: sources/gaming/wine/dlls/ddraw/tests/ddraw1.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/ddraw/tests/ddraw1.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw1.c/chunk-45f18f14840c-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw1.c/chunk-45f18f14840c-00002-of-00003_research.md` |
| 3 | 524288-730405 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw1.c/chunk-45f18f14840c-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-45f18f14840c-00001-of-00003`

## `sources/gaming/wine/dlls/ddraw/tests/ddraw1.c` (chunk 1/3) — Research Notes

### Purpose
This chunk is a large conformance test suite for legacy DirectDraw/Direct3D (ddraw1-era interfaces) behavior, primarily validating Wine against native Windows semantics across device types, drivers, and OS versions.

### Important symbols and configuration
- Global state:
  - `is_ddraw64`, `registry_mode`, `foreground`, `pDwmIsCompositionEnabled`
  - Message expectation machinery: `struct message`, `expect_messages`, `test_proc`
- Core setup helpers:
  - `create_ddraw()`, `create_window()`, threaded window helpers, foreground window thread.
  - `create_device_ex()` / `create_device()` create D3D device via surface QI, with depth buffer fallback order `{16, 32, 24}`.
  - `create_viewport()`, material creation helpers, `restore_surfaces()`.
- Numeric/pixel comparators:
  - `compare_float()` (ULP-based), `compare_vec4()`, `compare_color()`, `get_surface_color()`, `fill_surface()`.
- Execute-buffer instruction emitters:
  - `emit_process_vertices`, `emit_set_rs/ls/ts`, `emit_tquad`, `emit_tri_indices`, `emit_texture_load`, `emit_end`, `set_execute_data`.
- Display mode persistence:
  - `save_display_modes()` / `restore_display_modes()`, `set_display_mode()`.

### Test coverage in this chunk
- Cooperative level semantics:
  - `DDSCL_*` combinations, focus/window ownership, `DDSCL_CREATEDEVICEWINDOW`, threaded window cases.
- Window/system interaction:
  - wndproc replacement/restore, style/topmost/visibility transitions, activation (`WM_ACTIVATEAPP`), message sequencing.
- Display mode transitions:
  - `SetDisplayMode`, `RestoreDisplayMode`, primary-surface lost/restore behavior, single/multi-object, multi-monitor restoration rules.
- Surface and object behavior:
  - interface mismatch tolerance, QI matrices for surfaces/devices, lock/unlock/discard, attachment rules, caps validation.
- Rendering correctness:
  - z-enable path, texture color-key + blending interaction, clear rect count semantics, flip chain behavior, palette behavior in 8bpp.
- Clipper and blit semantics:
  - clip list ownership, region behavior, `Blt` vs `BltFast` constraints.

### Dependencies
- Windows APIs: windowing, GDI/display (`EnumDisplaySettings*`, `ChangeDisplaySettings*`, `GetSystemMetrics`, message pump).
- COM/DirectX legacy interfaces: `IDirectDraw*`, `IDirectDrawSurface*`, `IDirect3D*`, execute buffers, materials/viewports.
- Wine test harness macros: `ok`, `todo_wine`, `broken`, `flaky`, `skip`, `win_skip`.

### Integration role
This file acts as executable behavioral spec for Wine’s ddraw implementation, including many native quirks and vendor-specific exceptions (Nvidia/AMD/Intel/VMware/WARP). It protects compatibility-sensitive paths used by old games and graphics apps.

### Risks and fragility
- Highly stateful/global tests; ordering matters.
- Timing/race sensitivity (`flush_events`, `Sleep`, focus changes, async message delivery).
- Environment/hardware variance: explicit `broken/flaky/todo_wine` branches.
- High-impact operations: live display mode changes and fullscreen transitions.
- Driver hazards are documented (e.g., Intel flippable texture BSOD risk path is skipped).

### Study notes
- Treat helper functions as a mini framework reused by many tests; understanding them first reduces complexity.
- Message expectation arrays are key to validating subtle behavioral contracts.
- Mode-restore logic is especially dense; track “current mode vs registry mode vs ddraw-set mode” separately.
- Chunk ends mid-`test_pixel_format`; remaining chunks likely complete that test and include final registration/entrypoint logic.

### Chunk 2: `chunk-45f18f14840c-00002-of-00003`

## `sources/gaming/wine/dlls/ddraw/tests/ddraw1.c` (chunk `00002/00003`)

### Purpose in this chunk
This chunk is a dense compatibility test block for legacy DirectDraw/Direct3D (mostly D3D1-era interfaces). It codifies Windows driver/runtime behavior for:
- surface creation semantics (pitch, caps, mipmaps),
- palette and GDI/DC interoperability,
- blit correctness (color fill, colorkey, z/alpha flags, rect validation, cross-device),
- lost-surface lifecycle across cooperative-level transitions,
- fixed-function lighting/material/shading behavior,
- vertex transform edge cases (`IDirect3DViewport_TransformVertices`),
- overlay/YUV behavior and DWM-era quirks.

### Important symbols and configuration
Key test entrypoints in this chunk:
- `test_create_surface_pitch()`
- `test_mipmap()`
- `test_palette_complex()`
- `test_p8_blit()`
- `test_material()`
- `test_lighting()`
- `test_specular_lighting()`
- `test_palette_gdi()`
- `test_palette_alpha()`
- `test_lost_device()`
- `test_surface_desc_lock()`
- `test_texturemapblend()`
- `test_viewport_clear_rect()`
- `test_color_fill()`
- `test_colorkey_precision()`
- `test_range_colorkey()`
- `test_shademode()`
- `test_lockrect_invalid()`
- `test_yv12_overlay()`
- `dwm_enabled()`
- `test_offscreen_overlay()`
- `test_overlay_rect()`
- `test_blt()`
- `test_blt_z_alpha()`
- `test_cross_device_blt()`
- `test_getdc()`
- `test_transform_vertices()` (continues past chunk end)

Frequently asserted APIs/flags:
- DirectDraw: `CreateSurface`, `Blt`, `Lock/Unlock`, `GetDC/ReleaseDC`, `Set/GetColorKey`, `SetDisplayMode`, `RestoreDisplayMode`, `SetCooperativeLevel`.
- Surface caps/desc: `DDSCAPS_*`, `DDSD_*`, `DDPF_*`, FOURCC (`YUY2`, `UYVY`, `YV12`, `DXT*`).
- D3D execute path: `IDirect3DExecuteBuffer`, `emit_*` command builders, `D3DRENDERSTATE_*`, `D3DLIGHTSTATE_*`, `D3DTRANSFORMSTATE_*`.
- Compatibility guards: `broken(...)`, `todo_wine`, `win_skip`, vendor/driver probes like `ddraw_is_warp()`, `ddraw_is_nvidia()`, `ddraw_is_vmware()`.

### Dependencies
Internal helper dependencies (not defined in this chunk but used heavily):
- object setup helpers: `create_window`, `create_ddraw`, `create_device`, `create_viewport`, material builders.
- render readback helpers: `get_surface_color`, `compare_color`, vector compare helpers.
- execute-buffer emit helpers: `emit_set_rs`, `emit_set_ts`, `emit_process_vertices`, `emit_tquad`, `emit_tri_indices`, etc.
- test framework macros from Wine (`ok`, `skip`, `todo_wine`, `broken`).

Platform dependencies:
- Win32 GDI (`GetDIBColorTable`, `SelectPalette`, `GetPixel`, `GetObject`, DIBSECTION checks).
- DWM check via `DwmIsCompositionEnabled` when available.

### Integration role
This chunk acts as a behavior contract for Wine’s ddraw implementation against real Windows behavior, including buggy/undefined vendor-specific behavior. It protects regressions in:
- old game compatibility paths (palette-indexed surfaces, overlays, lost devices),
- pre-D3D7 execute-buffer semantics,
- interaction between GDI and DirectDraw surfaces,
- colorkey and blend state edge behavior that many legacy titles implicitly rely on.

### Risks and fragile areas surfaced
- Strong driver variance (WARP, Nvidia, AMD, VMware, old XP-era drivers) with many accepted broken paths.
- DWM/compositor interaction can invalidate overlay assumptions (`DDERR_OUTOFCAPS` paths).
- Some APIs have crash-prone invalid usages on Windows (documented in comments), so emulation must preserve failure modes carefully.
- Color key precision/range behavior is non-intuitive and format-dependent; naïve normalization will break tests.
- `GetDC` + lock interleavings and mip-level DC behavior are strict and easy to regress.
- Surface loss/restore behavior depends on cooperative mode and foreground state; subtle state machine expectations.

### Study notes
- Read this chunk as a matrix of “real-world quirks to preserve,” not idealized API usage.
- Comments are highly valuable: many explain why behavior is intentionally odd and tie it to specific games or OS versions.
- The execute-buffer tests are essential for understanding D3D1 pipeline expectations (`TRANSFORM`, `TRANSFORMLIGHT`, clip flags, offscreen flag reduction).
- Chunk ends mid-`test_transform_vertices()`; full conclusions for that function require the next chunk.

### Chunk 3: `chunk-45f18f14840c-00003-of-00003`

### `sources/gaming/wine/dlls/ddraw/tests/ddraw1.c` (chunk `3/3`)
**Purpose**
- Final portion of the DirectDraw/Direct3D1 conformance suite, focused on edge-case behavior: surface descriptors, execute buffers, color-keying semantics, clears/viewports, caps reporting, multi-device behavior, display/cooperative-mode/window interactions, and pixel conversion paths (including YUV).
- Encodes native-driver quirks explicitly (`broken`, `todo_wine`, vendor checks) so Wine can match real-world behavior rather than only spec text.

**Important symbols / configuration**
- Core test entrypoints in this chunk:  
  `test_display_mode_surface_pixel_format`, `test_surface_desc_size`, `test_texture_load`, `test_ck_operation`, `test_depth_readback`, `test_clear`, `test_enum_surfaces`, `test_execute_data`, `test_viewport`, `test_find_device`, `test_gdi_surface`, `test_alphatest`, `test_clipper_refcount`, `test_caps`, `test_d32_support`, `test_cursor_clipping`, `test_vtbl_protection`, `test_window_position`, `test_get_display_mode`, `test_texture_wrong_caps`, `test_filling_convention`, `test_enum_devices`, `test_pinned_sysmem`, `test_multiple_devices`, `test_sysmem_x_channel`, `test_yuv_blit`, `test_blit_to_self`, `test_clipper_in_exclusive_fullscreen`.
- Central orchestration: `START_TEST(ddraw1)` runs all tests in sequence after mode/foreground setup.
- Key behavior markers:
  - Driver gates: `ddraw_is_nvidia`, `ddraw_is_amd`, `ddraw_is_warp`.
  - Compatibility annotations: `todo_wine`, `broken`.
  - Cooperative levels and fullscreen transitions (`DDSCL_NORMAL`, `DDSCL_EXCLUSIVE | DDSCL_FULLSCREEN`) are heavily exercised.

**Dependencies**
- COM APIs: `IDirectDraw*`, `IDirectDrawSurface*`, `IDirect3D*`, `IDirect3DDevice*`, `IDirect3DExecuteBuffer*`, `IDirect3DTexture*`, `IDirect3DViewport*`, `IDirectDrawClipper*`.
- Windows APIs: window creation/focus, monitor enumeration, display modes, cursor clipping, memory protection query (`VirtualQuery`), region APIs.
- Local harness/helpers (defined elsewhere in file): creation helpers (`create_ddraw`, `create_device`, `create_viewport`), pixel probes (`get_surface_color`, `compare_color`), execute-buffer emitters (`emit_*`), and test harness macros (`ok`, `skip`, etc.).

**Integration role**
- Serves as high-coverage regression safety net for Wine’s ddraw/d3d1 stack.
- Captures interop contracts that games rely on (often undocumented), including intentionally odd legacy behavior (e.g., lax execute-data validation, key-source differences across interface versions, driver-dependent clear/clipping behavior).

**Risks / fragility**
- High platform variance: many assertions depend on GPU vendor, driver generation, OS version, and HAL vs HEL path.
- Global-state sensitivity: display mode, cooperative level, focus, cursor clip rect, and foreground window are mutated; failure in one step can cascade.
- Some tests intentionally probe unsafe/invalid object states (clipper/vtable/refcount abuse), which can expose heap/driver instability.

**Study notes**
- Prioritize these clusters when onboarding:
  1. Color key precedence and override semantics (`test_ck_operation`).
  2. Execute-buffer contract strictness vs permissiveness (`test_execute_data`).
  3. Viewport/clear coordinate semantics and clipping behavior (`test_clear`, `test_viewport`).
  4. Cross-device/shared-object behavior (`test_multiple_devices`).
  5. Format conversion and legacy pixel-path correctness (`test_yuv_blit`, sysmem X-channel tests).
- Treat `broken` and `todo_wine` paths as documented native divergence, not accidental noise.
