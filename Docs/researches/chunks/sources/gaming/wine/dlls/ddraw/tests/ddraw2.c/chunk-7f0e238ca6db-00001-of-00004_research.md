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
