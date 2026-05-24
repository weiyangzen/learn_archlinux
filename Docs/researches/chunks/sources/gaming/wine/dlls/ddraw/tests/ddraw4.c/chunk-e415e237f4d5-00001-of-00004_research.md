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
