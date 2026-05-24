# Research: sources/gaming/wine/dlls/ddraw/tests/ddraw2.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/ddraw/tests/ddraw2.c`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw2.c/chunk-7f0e238ca6db-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw2.c/chunk-7f0e238ca6db-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw2.c/chunk-7f0e238ca6db-00003-of-00004_research.md` |
| 4 | 786432-788361 | `Docs/researches/chunks/sources/gaming/wine/dlls/ddraw/tests/ddraw2.c/chunk-7f0e238ca6db-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7f0e238ca6db-00001-of-00004`

## `sources/gaming/wine/dlls/ddraw/tests/ddraw2.c` (chunk 1/4)

### Purpose
Large Wine conformance test suite for legacy DirectDraw2/Direct3D2 behavior on Windows-compatible implementations.  
This chunk focuses on:
- cooperative-level semantics (`DDSCL_*`)
- display mode switching / restoration
- surface creation, caps, locking, flipping, clipper behavior
- render-state and color/depth correctness
- COM `QueryInterface` and refcount contracts
- window message / wndproc side effects during fullscreen transitions

### Important symbols and configuration
- Global state:
  - `is_ddraw64`, `registry_mode`, `foreground`
  - `expect_messages` + `test_proc()` message matcher for strict Win32 event ordering
- Core helpers:
  - Creation: `create_ddraw()`, `create_device_ex()`, `create_viewport()`, material helpers
  - Pixel checks: `compare_color()`, `get_surface_color()`, `fill_surface()`
  - Mode safety: `save_display_modes()`, `restore_display_modes()`, `set_display_mode()`
  - Event timing: `flush_events()`, foreground-thread helpers
- Device/vendor branching:
  - `ddraw_is_warp()`, `ddraw_is_amd/intel/nvidia/vmware()`
  - many `broken()`, `todo_wine`, `flaky` guards encode known platform/driver differences

### Dependencies
- Win32 windowing/threading APIs (`CreateWindow`, message loop, `SetForegroundWindow`, `ChangeDisplaySettings*`, etc.)
- DirectDraw/Direct3D COM interfaces (`IDirectDraw2`, `IDirectDrawSurface*`, `IDirect3DDevice2`, `IDirect3DViewport2`, etc.)
- Wine test harness (`ok`, `skip`, `win_skip`, `todo_wine`, `broken`, `flaky`)

### Integration role
This file acts as behavioral spec-by-test for Wine’s `ddraw` + old `d3d` stack.  
It validates not just API return codes but system-visible side effects:
- HWND proc/style mutations
- message ordering (`WM_SIZE`, `WM_DISPLAYCHANGE`, `WM_ACTIVATEAPP`, etc.)
- display mode lifecycle across object release and multi-object contention
- compatibility with odd native quirks (driver bugs, legacy NT behavior)

### Risks and fragility
- High flake potential: timing-sensitive window/message assertions, async focus changes.
- Environment-invasive: changes display modes (including multi-monitor/registry paths); must restore robustly.
- Hardware/driver hazards explicitly noted (e.g., Intel BSoD risk, WARP crash skips, Nvidia/AMD quirks).
- Behavior differs across OS generations; many assertions are conditional by design.

### Study notes
- Read helpers first (`create_device_ex`, mode save/restore, message plumbing), then test blocks.
- Treat this as compatibility documentation: comments + `broken()/todo_wine` capture real native edge cases.
- Chunk ends mid-`test_flip`; full expectations for flip-chain validation continue in later chunks.

### Chunk 2: `chunk-7f0e238ca6db-00002-of-00004`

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

### Chunk 3: `chunk-7f0e238ca6db-00003-of-00004`

## CHUNK Notes — `sources/gaming/wine/dlls/ddraw/tests/ddraw2.c` (bytes 524288–786432)

### Purpose
This chunk is a large compatibility/spec-behavior test block for legacy `IDirectDraw2` / `IDirect3D2` paths. It validates API semantics that games depend on: surface/DC locking rules, color keying, viewport transforms, mode changes, device caps/enumeration, and many driver-specific edge cases.

### Important symbols / configuration
- Heavy use of legacy COM interfaces: `IDirectDraw2`, `IDirectDrawSurface(2/7)`, `IDirect3DDevice2`, `IDirect3DViewport2`, `IDirect3D2`.
- Key test fixtures/constants:
  - Pixel formats (`DDPIXELFORMAT`, many `D3DFMT_*` mappings and bitmasks).
  - Render states (`D3DRENDERSTATE_*`, alpha/blend/z/fog/cull).
  - Transform/viewport structs (`D3DTRANSFORMDATA`, `D3DVIEWPORT`, `D3DVIEWPORT2`, `D3DHVERTEX`).
  - Color key flags (`DDBLT_KEYSRC`, `DDBLT_KEYDEST`, `*OVERRIDE`).
- Behavior gates:
  - `todo_wine`, `broken(...)` for known native/Wine divergence.
  - GPU/driver checks (`ddraw_is_nvidia`, `ddraw_is_amd`, `ddraw_is_vmware`, `ddraw_is_warp`).
- Chunk starts mid-test and ends mid-`START_TEST(ddraw2)` call list.

### Dependencies
- Internal test helpers (not defined in this chunk): `create_window`, `create_ddraw`, `create_device(_ex)`, `create_viewport`, `get_surface_color`, `compare_color`, `fill_surface`, etc.
- Win32/GDI APIs: `CreateWindowA`, `GetObjectA`, `ClipCursor`, `EnumDisplaySettingsA`, `EnumDisplayMonitors`, window proc/focus handling.
- DirectDraw/Direct3D runtime behavior, including hardware/driver-specific quirks.

### Integration role
- This is conformance coverage for Wine’s ddraw implementation against Windows behavior.
- Tests encode subtle contract details (including undefined/unsafe legacy behavior) used by old games.
- `START_TEST(ddraw2)` orchestrates many focused tests; this chunk contributes most of that suite’s compatibility matrix.

### Risks and fragile areas
- Driver-dependent expectations are extensive; regressions can be false positives without vendor-aware baselines.
- Some tested paths intentionally probe crash-prone/invalid-parameter behavior (null pointers, invalid sizes, stale references).
- Interface-version differences (`Surface2` vs `Surface7`) affect semantics (notably destination color key source).
- Timing/windowing/cooperative-level tests can be flaky in CI or window-manager-dependent environments.
- Many expectations are empirical (“no scheme found”, old hardware comments), so refactors can accidentally “clean up” behavior games rely on.

### Study notes
- `TransformVertices` section is especially valuable: it documents real output layout/stride behavior, clipping flags, and `dwOffscreen` semantics (logical AND of flags).
- Color key tests are a dense reference for precedence: surface key vs override key vs missing key vs interface version.
- Surface desc size tests clarify strict struct-size validation across API generations.
- Viewport/clear/filling-convention tests capture rasterization rules and coordinate-space gotchas that are easy to break in translation layers.
- Multi-device tests show state/material/texture handle isolation assumptions across devices sharing surfaces/ddraw instances.

### Chunk 4: `chunk-7f0e238ca6db-00004-of-00004`

### CHUNK Notes — `sources/gaming/wine/dlls/ddraw/tests/ddraw2.c` (chunk-7f0e238ca6db-00004-of-00004)

**Purpose**
- This chunk is a long sequential invocation list of test routines, likely the tail of the file’s top-level test entrypoint.
- It orchestrates coverage across DirectDraw/Direct3D behavior areas (surface ops, palettes, blits, overlays, caps, device/state handling, viewport/render state, etc.).

**Important symbols / configuration**
- Direct test calls like `test_flip()`, `test_blt()`, `test_caps()`, `test_clear()`, `test_enum_devices()`, etc.
- Parameterized runner calls:
  - `run_for_each_device_type(test_rt_caps);`
  - `run_for_each_device_type(test_texture_wrong_caps);`
- No explicit configuration constants are shown in this chunk; behavior appears driven by call order and helper test functions defined elsewhere.

**Dependencies**
- Depends on many local test functions (`test_*`) and at least one iteration helper (`run_for_each_device_type`).
- Implicit dependency on shared test harness/runtime setup done earlier in file (not visible in this chunk).

**Integration role**
- Acts as the integration spine for the suite: executes all targeted scenarios in a fixed order.
- Includes both feature tests and regression-style edge tests (e.g., lock invalidation, lost device, cross-device blit, clipper behavior).

**Risks / maintenance concerns**
- Strong order dependence risk: sequential calls can hide inter-test coupling if shared state is not fully reset between tests.
- Adding/removing tests here can unintentionally affect later tests due to global device/window/graphics state.
- Duplicate-domain coverage exists (many similar blit/palette/surface tests), so failures may be noisy without clear grouping.

**Study notes**
- For deeper understanding, trace:
  1. Definition of this dispatcher function (likely the test entrypoint).
  2. `run_for_each_device_type()` to understand device matrix coverage.
  3. High-value stateful tests first: `test_lost_device`, `test_d3d_state_reset`, `test_multiple_devices`, `test_clipper_in_exclusive_fullscreen`.
- Useful categorization for review: surface lifecycle, format/palette, blit/overlay, device/caps, render-state/geometry, window/cooperative-level behavior.
