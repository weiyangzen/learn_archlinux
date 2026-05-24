## `sources/gaming/wine/dlls/d3d8/tests/device.c` (CHUNK `chunk-9055ed57fee4-00001-of-00002`)

### Purpose
Large Direct3D 8 conformance/regression test file for Wine.  
This chunk focuses on device creation/reset, resource lifetime semantics, shader/caps validation, fullscreen/window message behavior, mode switching, cursor behavior, and many API edge cases to match native Windows behavior.

### Important symbols / configuration
- `struct device_desc` + flags:
  - `CREATE_DEVICE_FULLSCREEN`
  - `CREATE_DEVICE_FPU_PRESERVE`
  - `CREATE_DEVICE_SWVP_ONLY`
  - `CREATE_DEVICE_LOCKABLE_BACKBUFFER`
- Core helpers:
  - `create_device()` with fallback logic (depth format + VP mode switching).
  - `reset_device()` wrapper around `IDirect3DDevice8_Reset`.
  - `save_display_modes()` / `restore_display_modes()` for display state hygiene.
  - `flush_events()` to drain pending window/X11 messages before assertions.
- Refcount/assert macros:
  - `CHECK_CALL`, `CHECK_RELEASE`, `CHECK_REFCOUNT`, `CHECK_SURFACE_CONTAINER`, etc.
- Shader blobs:
  - `simple_vs`, `simple_ps` used across shader creation/validation tests.
- Global test harness state for wndproc tests:
  - `expect_messages`, `filter_messages`, `device_window`, `focus_window`, `focus_test_device`, etc.
- Dynamic entry points:
  - `ValidateVertexShader`, `ValidatePixelShader` function pointers (used by `test_validate_vs/ps`).

### Dependencies
- D3D8 COM interfaces (`IDirect3D8`, `IDirect3DDevice8`, textures/surfaces/swapchains/shaders).
- Win32 APIs: windowing, message pump, display mode APIs, monitor APIs, threading/events.
- Wine test framework (`wine/test.h`): `ok`, `skip`, `todo_wine`, `broken`, `flaky`, `trace`.

### Integration role
- Serves as a behavior contract for Wine’s D3D8/wined3d implementation.
- Encodes many native quirks (including known divergences via `todo_wine`/`broken`) so regressions are caught during CI.
- Particularly critical for compatibility-sensitive games relying on undocumented/quirky D3D8 behavior.

### Risks / fragile areas
- Highly environment-sensitive:
  - Window manager/focus model differences (X11/KDE/FVWM/focus-follows-mouse).
  - DPI/scaling effects, virtual desktop constraints, cursor control limitations.
- Timing/race susceptibility:
  - Message ordering assertions and cooperative-level transitions can be flaky.
- System-impacting operations:
  - Frequent fullscreen/mode changes; failures can affect subsequent tests if cleanup misses.
- Intentional assumptions that may fail on unusual hardware/drivers:
  - e.g., expecting `D3DMULTISAMPLE_15_SAMPLES` unavailable.
- Contains crash-avoidance guards for known native crashes (`if (0)` blocks), showing dangerous API edges.

### Study notes
- Useful mental grouping of tests in this chunk:
  1. Resource/refcount/container semantics (`test_refcount`, `test_surface_get_container`, `test_volume_get_container`).
  2. Reset/device-lost behavior and resource pool rules (`test_reset`, `test_reset_resources`, depth-stencil reset/size tests).
  3. Window/focus/mode interaction (`test_wndproc*`, `test_mode_change`, `test_window_style`, `test_device_window_reset`).
  4. Shader/version/validation behavior (`test_shader*`, `test_validate_vs`, `test_validate_ps`).
  5. Misc state/limits/cursor/lock behavior (`test_cursor*`, `test_texture_stage_states`, `test_lockrect_invalid`, etc.).
- The chunk ends mid-`test_private_data`; full conclusions on private-data semantics require chunk 2.
