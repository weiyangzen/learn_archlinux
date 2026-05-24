# Research: sources/gaming/wine/dlls/d3d9/tests/Makefile.in

Source group: `group-018619-ea9c6ffd9e98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/d3d9/tests/Makefile.in`
- **Purpose:** Build recipe for the `d3d9` Wine test module.
- **Key config/symbols:**
  - `TESTDLL = d3d9.dll`: test binary target namespace.
  - `IMPORTS = d3d9 user32 gdi32`: links tests against D3D9 and Win32 windowing/graphics APIs.
  - `SOURCES = d3d9ex.c device.c stateblock.c visual.c`: test coverage split by topic.
- **Dependencies/integration role:** Integrates this file’s tests into Wine’s conformance test harness; `d3d9ex.c` is one slice of a broader d3d9 behavior suite.
- **Risks:** Minimal in file itself; risk is mainly missing/incorrect source registration causing tests not to build/run.

## FILE: `sources/gaming/wine/dlls/d3d9/tests/d3d9ex.c`
- **Purpose:** Large conformance test suite for `IDirect3D9Ex` / `IDirect3DDevice9Ex` behavior versus native Windows, including creation paths, reset semantics, resource rules, swapchains, shader validation, focus/window-proc behavior, and rendering sanity checks.
- **Important symbols/configuration:**
  - Globals: `d3d9_handle`, `registry_mode`, function ptr `pDirect3DCreate9Ex`.
  - Device setup flags: `CREATE_DEVICE_FULLSCREEN`, `CREATE_DEVICE_NOWINDOWCHANGES`, `CREATE_DEVICE_SWVP_ONLY`.
  - Core helpers: `create_device()`, `reset_device()`, `create_window()`, `flush_events()`, `get_pixel_color()`, `color_match()`.
  - Test entrypoint: `START_TEST(d3d9ex)` dynamically loads `d3d9.dll`, resolves `Direct3DCreate9Ex`, validates current vs registry display mode, registers window class, then runs all test cases.
- **Dependencies:**
  - Wine test framework (`wine/test.h`) with `ok`, `skip`, `todo_wine`, `broken`, `flaky_wine`.
  - Direct3D9Ex COM APIs (`d3d9.h`) and many Win32 APIs (`CreateWindow`, `ChangeDisplaySettings*`, message loop/focus APIs, GDI `GetDC`/`BitBlt`).
  - Runtime behavior depends heavily on GPU driver capabilities and desktop/window manager behavior.
- **Integration role:**
  - Acts as a behavioral spec for Wine’s D3D9Ex implementation.
  - Encodes native quirks explicitly (Vista/Win7/Win10 notes, WARP exceptions, WM ordering differences) so regressions are catchable across backends/drivers.
- **Major risk areas captured by tests:**
  - **Nondeterminism/flakiness:** focus, `WM_*` ordering, occlusion/mode-change reporting, compositor/window-manager differences.
  - **System-global side effects:** fullscreen/mode switches; test guards try to restore modes and skip unsafe setups.
  - **Driver variance:** shader cap limits, format support (`ATI2`, depth formats), WARP-specific broken paths.
  - **State/resource lifetime complexity:** Reset/ResetEx behavior with bound/default-pool/implicit resources, retained render states, swapchain/backbuffer identity changes.
- **Study notes:**
  - Read in clusters: `QI/interface tests` → `display mode/swapchain` → `reset/reset_ex` → `window proc/style/focus` → `resource legality` → `draw/path correctness`.
  - `todo_wine` and `broken(...)` mark known divergence/acceptable native variance; these are high-value points when investigating failures.
  - `test_wndproc*` is the most brittle and platform-sensitive area; it validates message-level contracts, not just API return codes.

