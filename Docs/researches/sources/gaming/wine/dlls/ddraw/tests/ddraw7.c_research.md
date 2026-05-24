# Research: sources/gaming/wine/dlls/ddraw/tests/ddraw7.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/ddraw/tests/ddraw7.c`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw7.c/chunk-77091775d258-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw7.c/chunk-77091775d258-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw7.c/chunk-77091775d258-00003-of-00004_research.md` |
| 4 | 786432-924926 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw7.c/chunk-77091775d258-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-77091775d258-00001-of-00004`

## `sources/gaming/wine/dlls/ddraw/tests/ddraw7.c` (Chunk 1/4, bytes 0-262144)

### Purpose
This chunk is a large DirectDraw7/Direct3D7 conformance test suite for Wine, focused on:
- cooperative level semantics (`DDSCL_*`),
- display mode changes and restoration,
- surface/device creation behavior,
- rendering correctness (transform, lighting, fog, depth, color key),
- COM interface/query/refcount correctness,
- window/message side effects during fullscreen/exclusive transitions.

It codifies many native Windows quirks so Wine can match real behavior.

### Important symbols and configuration
- Global function pointers/state:
  - `pDirectDrawCreateEx`, `pDwmIsCompositionEnabled`
  - `registry_mode`, `foreground`, `hw_device_guid`
  - `expect_messages`, `focus_test_ddraw`, `activateapp_testdata`
- Utility structs:
  - math helpers: `vec2/vec3/vec4`
  - test harness: `ddraw_test_context`, `message`, `qi_test`
- Core helpers:
  - object/setup: `create_ddraw()`, `create_device_ex()`, `create_device()`, `init_3d_test_context*()`
  - lifecycle: `release_test_context_()`, `get_depth_stencil()`
  - pixel/assertion helpers: `get_surface_color()`, `compare_color()`, `fill_surface()`, `check_rect_()`
  - mode/window infra: `save_display_modes()`, `restore_display_modes()`, `set_display_mode()`, foreground/window-thread helpers
- Heavy use of behavior markers:
  - `ok`, `skip`, `todo_wine`, `flaky`, `broken` for expected platform divergence.

### Dependencies
- Win32 APIs: windowing, message loop, threading, events, display settings (`ChangeDisplaySettings(Ex)`, `EnumDisplaySettings`, `EnumDisplayDevices`, `GetSystemMetrics`, etc.).
- DirectX legacy COM APIs:
  - DirectDraw7 (`IDirectDraw7`, `IDirectDrawSurface7`, `IDirectDrawClipper`)
  - Direct3D7 (`IDirect3D7`, `IDirect3DDevice7`, vertex buffers, transforms, render states)
- Wine test framework: `wine/test.h` and `d3d.h`.

### Integration role
- Acts as a specification-by-test for Wine’s `ddraw`/`d3d7` compatibility layer.
- Covers both correctness and edge-case compatibility, including vendor/OS-specific deviations.
- Serves as regression guardrails for window management, display mode restoration, and rendering pipeline behavior.

### Risks and fragility points
- System-impacting tests:
  - Changes real display modes and monitor settings; relies on robust restore paths.
- Timing/race sensitivity:
  - foreground focus, message ordering, X11/event flushing, multithreaded window creation.
- Platform variability:
  - many `broken/flaky/todo_wine` branches for specific Windows versions/drivers (NVIDIA/AMD/WARP/software paths).
- Incomplete chunk:
  - ends mid-function (`test_coop_level_activateapp`), so final cleanup/expectations for that test are not visible yet.

### Study notes
- Most critical area in this chunk is cooperative-level + mode-change behavior (`test_coop_level_mode_set*`, `test_window_style`, `test_wndproc`), because it combines COM state, window proc hooks, and OS-level mode transitions.
- Rendering tests (`test_process_vertices`, lighting/specular/fog/color-key/depth blit) are valuable as empirical references for legacy D3D7 math/state semantics.
- `test_qi()` pattern is reusable for auditing COM interface exposure/refcount invariants.

### Chunk 2: `chunk-77091775d258-00002-of-00004`

## Chunk Notes: `sources/gaming/wine/dlls/ddraw/tests/ddraw7.c` (262144–524288)

### Purpose
This chunk is a large mid-file block of **DirectDraw7/Direct3D7 conformance tests**.  
It codifies Windows behavior for surface creation, caps normalization, palette handling, locking, flipping, lost-device flows, fog math, pixel/texture formats, and private data semantics so Wine can match real driver/runtime behavior.

### Important symbols and configuration
- Capability/support flags:
  - `SUPPORT_DXT1..5`, `SUPPORT_YUY2`, `SUPPORT_UYVY`
  - Heavy use of `DDSCAPS*`, `DDSCAPS2*`, `DDSD_*`, `DDPF_*`, `DDPCAPS_*`
- Key test entry points in this chunk:
  - `test_texturemanage`, `test_block_formats_creation`, `test_unsupported_formats`
  - `test_rt_caps`, `test_primary_caps`, `test_surface_lock`, `test_surface_discard`, `test_flip`
  - `test_set_surface_desc`, `test_user_memory_getdc`, `test_sysmem_overlay`
  - `test_primary_palette`, `test_surface_attachment`, `test_private_data`
  - `test_pixel_format`, `test_create_surface_pitch`, `test_mipmap`, `test_palette_complex`
  - `test_p8_blit`, `test_material`, `test_palette_gdi`, `test_palette_alpha`
  - `test_vb_writeonly`, `test_lost_device`, `test_resource_priority`
  - `test_surface_desc_lock`, `test_fog_interpolation`, `test_fog_process_vertices`
  - `test_negative_fixedfunction_fog`, `test_table_fog_zw`, `test_signed_formats`
  - `test_color_fill` begins but is truncated in this chunk.
- Callback/helpers:
  - Format enums: `test_block_formats_creation_cb`, `test_unsupported_formats_cb`
  - Attachment enum callback: `surface_counter`
  - Utility reset: `reset_ddsd()`

### Dependencies
- COM interfaces: `IDirectDraw7`, `IDirectDrawSurface7`, `IDirect3D7`, `IDirect3DDevice7`, `IDirectDrawPalette`, `IDirect3DVertexBuffer7`
- Win32/GDI/OpenGL interop APIs: `GetDC`, `GetDIBColorTable`, `SetPixelFormat`, `ChoosePixelFormat`, `BitBlt`, etc.
- In-file/shared test helpers (not defined in this chunk): `create_ddraw`, `create_window`, `create_device`, `fill_surface`, `get_surface_color`, `compare_color`, `set_display_mode`, `enum_z_fmt`, etc.
- Wine test harness macros: `ok`, `skip`, `win_skip`, `todo_wine`, `broken`

### Integration role
This is a behavior-spec layer for Wine’s `ddraw` implementation:
- Encodes expected HRESULTs/caps mutations and edge-case precedence.
- Captures vendor/runtime differences with `broken()` and `todo_wine`.
- Guards unsupported environments via caps checks and dynamic skips.
- Validates COM lifetime behavior via explicit refcount assertions.

### Risks and fragility points
- Strongly hardware/driver dependent; many tests branch on capabilities and known GPU quirks.
- Some operations are documented as crash-prone on specific drivers (e.g., certain `SetPriority` and flip/caps combinations).
- `is_ddraw64` paths expect `E_NOINTERFACE` in cases where 32-bit behavior differs.
- Lost-device / exclusive-mode tests are timing and focus sensitive (foreground window transitions).
- Fog/palette/YUV/P8 behavior varies across WARP, old GPUs, and OS generations; false negatives are possible if environment assumptions drift.

### Study notes
- Common pattern: table-driven structs define `caps/flags/input -> expected hr/output`.
- The tests distinguish runtime normalization from caller input (e.g., caps/pitch/placement adjustments after `CreateSurface`).
- `SetSurfaceDesc` coverage is unusually deep: accepted flag combos, ignored fields, required co-flags (`LPSURFACE`), alignment constraints, and invalid-param priority.
- Palette tests separate:
  - object-level palette state,
  - DC/DIB color table snapshots,
  - primary/system palette interactions in 8bpp exclusive mode.
- Fog tests probe both rasterized output and `ProcessVertices` results, including negative-Z behavior and table-vs-vertex fog precedence.
- This chunk ends mid-`test_color_fill`; final expectations and cleanup for that function are outside this partial view.

### Chunk 3: `chunk-77091775d258-00003-of-00004`

## `sources/gaming/wine/dlls/ddraw/tests/ddraw7.c` (CHUNK `00003/00004`)

**Scope note**
- This chunk is a partial view: it starts mid-test (surface `Blt`/fill behavior) and ends mid-`test_gdi_surface()` setup.

**Purpose**
- Exercises DirectDraw7 / Direct3D7 conformance in Wine against native Windows behavior, with heavy focus on edge cases: `Blt` flag semantics, color-key behavior, overlay rules, lock/DC interop, surface descriptor validation, texture loading, viewport/clear behavior, clip planes, and depth readback correctness.
- Encodes known cross-driver / cross-OS quirks using `todo_wine`, `broken()`, `skip()`, and vendor guards.

**Important symbols / configuration**
- Core COM interfaces: `IDirectDraw7`, `IDirectDrawSurface7`, `IDirect3D7`, `IDirect3DDevice7`, `IDirect3DVertexBuffer7`, plus older `IDirectDrawSurface`/`IDirectDrawSurface3` in compatibility checks.
- Critical flag families:
  - Surface creation/caps: `DDSD_*`, `DDSCAPS_*`, `DDSCAPS2_*`, `DDPF_*`.
  - Blit/keying: `DDBLT_*`, `DDBLTFAST_*`, `DDCKEY_*`, `DDBLTFX`.
  - D3D states/stages: `D3DRENDERSTATE_*`, `D3DTSS_*`, `D3DTOP_*`, `D3DFVF_*`.
- Helper/infra hooks repeatedly used: `create_window()`, `create_device()`, `create_ddraw()`, `get_surface_color()`, `compare_color()`, `check_rect()`, `get_depth_stencil()`, `ddraw_is_*()` vendor/backend detectors.
- The chunk includes explicit behavior contracts for return codes (`DD_OK`, `DDERR_*`, `E_NOTIMPL`, `E_FAIL`, etc.) and refcount lifetime checks after release.

**Dependencies**
- Depends on Win32 windowing/GDI (`HWND`, `HDC`, `GetObjectType`, `CreateCompatibleDC`, etc.) and legacy DirectX 7 COM APIs.
- Runtime behavior depends on GPU/driver/backend specifics (AMD/NVIDIA/WARP/VMware) and OS composition state (DWM on/off).
- Uses timing APIs (`QueryPerformanceCounter/Frequency`) for synchronization heuristics in `test_map_synchronisation()`.

**Integration role**
- Acts as regression/spec lock for Wine’s `ddraw` implementation, especially where “correct” behavior is undocumented or historically inconsistent.
- Many tests intentionally preserve native oddities (e.g., destination key source differences by interface version, range key collapse, overlay restrictions, cube/mipmap load quirks), so they define compatibility targets rather than ideal API design.

**Risks / fragility areas**
- Hardware- and driver-dependent expectations are broad; some tests allow multiple valid outcomes, which can hide subtle regressions.
- Timing-based synchronization inference (`test_map_synchronisation`) can be flaky on slow/limited hardware.
- Overlay/DWM tests are environment-sensitive; behavior changes by OS generation and composition support.
- Depth readback checks are known problematic across vendors/formats; some formats are effectively “best effort.”
- Several comments note native crashes/hangs for specific paths, indicating high-risk API surfaces.

**Study notes (high-value function clusters)**
- `test_texcoordindex()`: verifies multi-stage texture coordinate routing and texture transform interactions.
- `test_colorkey_precision()`, `test_range_colorkey()`, `test_ck_operation()`: deep coverage of source/destination key semantics, override behavior, range handling, and vendor bugs.
- `test_getdc()`, `test_get_surface_from_dc()`, `test_lockrect_invalid()`, `test_surface_desc_size()`: API contract strictness for descriptors, lock/DC mutual exclusion, and COM-version behavioral differences.
- `test_blt()`, `test_blt_z_alpha()`, `test_cross_device_blt()`: `Blt` rectangle validity, unsupported alpha/z flags behavior, and cross-device transfer constraints.
- `test_compute_sphere_visibility()`, `test_clip_planes_limits()`, `test_texture_stages_limits()`, `test_set_render_state()`: capability limits and state-machine correctness.
- `test_device_load()`: substantial mip/cube texture load validation, including palette/color-key propagation and OS-dependent coordinate-level quirks.
- `test_clear()`, `test_viewport()`, `test_depth_readback()`, `test_color_vertex()`, `test_edge_antialiasing_blending()`: rendering correctness around viewport clipping, depth precision, color source selection, and blend behavior.

### Chunk 4: `chunk-77091775d258-00004-of-00004`

## Chunk Notes: `ddraw7.c` (partial, tail section)
File: [sources/gaming/wine/dlls/ddraw/tests/ddraw7.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ddraw/tests/ddraw7.c)

### Purpose
This chunk is a dense conformance/regression test block for DirectDraw7/Direct3D7 behavior, mostly validating Windows-native semantics that Wine must match. It covers surface flipping, state blocks, caps reporting, format conversion, display-mode/fullscreen behavior, clipper semantics, user-memory surfaces, YUV blits, and multi-device isolation.

### Important symbols and configuration
- `test_gdi_surface()` tail: validates `GetGDISurface()` / `FlipToGDISurface()` behavior across non-flippable vs flippable primary surfaces.
- `test_multiply_transform()`: checks `MultiplyTransform()` across world/view/projection/texture transforms and interaction with state blocks.
- `test_alphatest()`: exhaustive alpha compare-function matrix (`D3DCMP_*`) with `ALPHAREF` edge behavior.
- `test_clipper_refcount()`: deep COM lifetime/refcount and invalid-pointer/vtable robustness checks for `IDirectDrawClipper`.
- `test_begin_end_state_block()`: state block begin/end error-path semantics (`D3DERR_INBEGINSTATEBLOCK`, `D3DERR_NOTINBEGINSTATEBLOCK`).
- `test_caps()`, `test_d32_support()`: HAL/HEL caps expectations, z-buffer depth support, hardware-only and emulation-only creation paths.
- `test_surface_format_conversion_alpha()`: cross-format blit conversion checks (RGBA/RGBX/16-bit/DXT1/2/3) with sysmem/vidmem permutations.
- `test_compressed_surface_stretch()`: compressed format stretch/blit correctness and known driver quirks.
- Display/desktop behavior: `find_different_mode_callback()`, `test_cursor_clipping()`, `test_window_position()`, `test_get_display_mode()`.
- Device/resource behavior: `test_texture_wrong_caps()`, `test_filling_convention()`, `test_enum_devices()`, `test_multiple_devices()`, `test_vb_desc()`, `test_d3d_state_reset()`.
- Memory/data-path tests: `test_user_memory()`, `test_sysmem_x_channel()`, `test_yuv_blit()`, `test_blit_to_self()`.
- `START_TEST(ddraw7)`: orchestrates full suite and runtime gating (capability checks, mode checks, DWM presence, foreground thread).

### Dependencies and integration role
- Depends on Win32 + DirectDraw/Direct3D COM APIs and Wine test infrastructure (`ok`, `todo_wine`, `win_skip`, context push/pop).
- Relies on many helper routines/types defined elsewhere in the same file or companion test utilities (`create_window`, `create_device`, `fill_surface`, `get_surface_color`, `compare_color`, etc.).
- Integrates as the final high-coverage validation layer for `ddraw` + `wined3d` compatibility; failures here usually indicate behavior mismatches vs Windows, not just unit-level bugs.

### Risks and fragility points
- Strong hardware/driver sensitivity: many branches document NVIDIA/AMD/WARP differences and use `todo_wine`/skips.
- Timing/event sensitivity around mode switches, foreground activation, fullscreen transitions (`flush_events`, window manager effects).
- Undefined/unsafe-pointer probes in clipper tests can expose heap corruption on some native setups (explicitly noted in comments).
- Format conversion tests may fail due to platform-specific sw/hw blit paths, not only core logic defects.

### Study notes
- Treat this chunk as “behavioral contract” documentation for legacy DDraw/D3D7.
- Prioritize reading tests with explicit native/Wine divergence comments; they encode known compatibility debt.
- `START_TEST` ordering is useful for mapping subsystem coverage and for bisecting regressions by test family.
