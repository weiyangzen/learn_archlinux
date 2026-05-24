# Research: sources/gaming/wine/dlls/ddraw/tests/visual.c

Source group: `group-018728-bfa1c41d7d08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ddraw/tests/visual.c`

### Purpose
Visual regression test suite for Wine’s DirectDraw/Direct3D paths (primarily D3D7, plus legacy D3D3/DX1 cases). It validates rendered output by sampling pixels and comparing expected colors under specific render-state and surface-management scenarios.

### Important symbols / configuration
- Global test objects:
  - `window`, `DirectDraw`, `Surface`, `depth_buffer`, `Direct3D`, `Direct3DDevice`
  - `refdevice` (guards known refdevice crash paths)
  - `pDirectDrawCreateEx` (resolved dynamically from `ddraw.dll`)
- Setup/teardown:
  - `createObjects()` builds fullscreen DD7 + D3D7 device, primary 3D surface, z-buffer.
  - `releaseObjects()` releases DX7 resources.
- Pixel validation helpers:
  - `compare_uint()`, `color_match()` (tolerance-based channel compare)
  - `getPixelColor()` / `D3D3_getPixelColor()` copy front/primary to system-memory offscreen surface before locking.
  - `getPixelColor_GDI()` uses `GetDC` + `GetPixel` for DX1-era test.
- Core test routines:
  - `fog_test()` tests table fog vs vertex fog behavior, transformed/untransformed vertices, and world/projection transforms.
  - `offscreen_test()` tests rendering to offscreen texture target then compositing back.
  - `test_blend()` compares alpha blending behavior on framebuffer (no alpha) vs alpha-capable texture render target.
  - `rhw_zero_test()` checks `XYZRHW` draw behavior with `rhw = 0`.
  - `cubemap_test()` verifies cubemap face selection and sampling colors.
  - `depth_clamp_test()` explores clipping vs clamping interactions with `D3DRENDERSTATE_CLIPPING`, TL/non-TL verts, and z-range.
  - `D3D3_ViewportClearTest()` validates D3D3 viewport clear semantics and active-viewport behavior.
  - `DX1_BackBufferFlipTest()` validates DX1 attached backbuffer flip behavior.
- Entry point:
  - `START_TEST(visual)` runs sanity pixel checks first, then executes tests in order; releases DX7 before legacy D3D3/DX1 tests.

### Dependencies
- Headers/APIs: `wine/test.h`, `ddraw.h`, `d3d.h`, Win32 windowing (`RegisterClassA`, `CreateWindowA`, `DestroyWindow`).
- COM interfaces across generations:
  - DDraw: `IDirectDraw`, `IDirectDraw4`, `IDirectDraw7`, related surfaces.
  - D3D: `IDirect3D3`, `IDirect3D7`, `IDirect3DDevice3`, `IDirect3DDevice7`, `IDirect3DViewport3`.
- Hardware/driver capability branching:
  - `D3DPRASTERCAPS_FOGTABLE`, `D3DPTEXTURECAPS_CUBEMAP`, and unsupported paths (`skip`, `win_skip`, `broken`, `todo_wine`).

### Integration role
Acts as a conformance guard for Wine’s DirectDraw/Direct3D implementation details that are hard to assert via API return codes alone. It encodes expected legacy runtime behavior (including quirks) and protects against regressions in rendering state handling, surface attachment/flip, and capability-dependent paths.

### Risks / fragility
- Highly environment-sensitive: GPU/driver/virtualization differences are explicitly handled in places (`broken(...)`, VMware/refdevice skips) but still brittle.
- Fullscreen mode and display mode changes can fail or vary (`24/32bpp fallback`, unsupported modes).
- Pixel-exact assertions need tolerances; some checks still require exact values and may be flaky across implementations.
- Mixed API generations in one file increase maintenance complexity and coupling.

### Study notes
- The file is effectively a behavior spec for old DirectX semantics in Wine; comments explain expected rules (especially fog and depth clipping/clamping).
- `getPixelColor()` design (blit-to-system-memory before lock) is key to compatibility with implementations that reject front-buffer locks.
- `START_TEST(visual)` includes sanity checks specifically to avoid false positives when readback is unreliable.
- Legacy sections (`D3D3_ViewportClearTest`, `DX1_BackBufferFlipTest`) are separate post-`releaseObjects()` to isolate interface lifetime and generation-specific behavior.

