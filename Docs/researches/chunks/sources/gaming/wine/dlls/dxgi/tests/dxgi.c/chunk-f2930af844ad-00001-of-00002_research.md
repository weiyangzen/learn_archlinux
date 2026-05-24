## CHUNK Notes: `sources/gaming/wine/dlls/dxgi/tests/dxgi.c` (bytes `0-262144`, part 1/2)

### Purpose
This chunk is the main test harness for Wine’s DXGI behavior across D3D10, D3D11, and D3D12 paths. It validates COM interface contracts, adapter/output enumeration, swapchain creation/resizing/present/fullscreen transitions, display mode matching, and resource semantics against Windows behavior (including version-specific quirks).

### Important symbols / configuration
- Global config:
  - `use_adapter_idx`, `use_warp_adapter`, `use_mt` select adapter path and multithreaded test execution.
  - `registry_mode` stores desktop mode baseline.
  - `DEFAULT_FRAME_LATENCY=3`, `MAX_FRAME_LATENCY=16`.
- Dynamic API entrypoints:
  - `pCreateDXGIFactory1/2`, `pD3D11CreateDevice`, `pD3D12CreateDevice`, `pD3D12GetDebugInterface`.
  - `pD3DKMT*` for VidPN ownership checks.
- Test infra helpers:
  - `queue_test()`, `run_queued_tests()` and `thread_func()` for MT execution.
  - Assertions/macros: `check_interface`, `check_mode_desc`, `check_adapter_desc`, `check_output_desc`, fullscreen-state helpers.
  - State models: `fullscreen_state`, `swapchain_fullscreen_state`.
- Key behavior helpers:
  - Device/factory/swapchain creation wrappers (`create_device`, `create_d3d11_device`, `create_d3d12_device`, `create_swapchain`).
  - Fullscreen expectation computation (`compute_expected_swapchain_fullscreen_state_after_fullscreen_change`).
  - Sync/timing helpers (`flush_events`, `wait_fullscreen_state`, `wait_for_fence`, `wait_device_idle`).

### Dependencies
- Windows/DXGI/D3D headers: `dxgi1_6.h`, `d3d11.h`, `d3d12.h`, `d3d12sdklayers.h`, `ddk/d3dkmthk.h`, `winternl.h`.
- Wine test framework: `wine/test.h` (`ok`, `skip`, `todo_wine`, `broken`, contexts).
- Heavy reliance on Win32 windowing/monitor/display APIs (`CreateWindowA`, `EnumDisplayDevicesW`, `ChangeDisplaySettingsExW`, `MonitorFromWindow`, etc.).

### Integration role
- Acts as conformance/regression suite for Wine’s DXGI implementation.
- Bridges multiple backend/device models (D3D10/11/12) under the same behavior checks.
- Encodes expected Windows compatibility details, including known cross-version divergences (`todo_wine`, `broken`, Win7/old WARP conditions).

### Risks and fragility
- Environment-sensitive/flaky areas:
  - Multi-monitor assumptions, fullscreen availability, remote desktop behavior, occlusion timing, and window Z-order interactions.
  - Time-based polling (`Sleep`, 2s loops) can be race-prone on slow/loaded systems.
- Side-effect risk:
  - Tests may alter display modes/fullscreen state; cleanup paths exist but failures could leave temporary display disruption.
- API-version variability:
  - Many branches depend on optional interfaces (`IDXGIFactory4`, `IDXGISwapChain3`, `IDXGIAdapter3`) and OS-era semantics.
- Partial chunk caveat:
  - This chunk ends mid-`test_multi_adapter`; remaining logic and test registration/entrypoint are in chunk 2.

### Study notes
- Focus first on helper/state-model functions; most tests build on them.
- Read families in order for mental model:
  1. Factory/adapter/output basics (`test_create_factory`, `test_adapter_*`, `test_output*`).
  2. Swapchain lifecycle (`test_create_swapchain`, `test_set_fullscreen`, `test_resize_target`, `test_swapchain_resize`, `test_swapchain_present`).
  3. Advanced/edge semantics (`test_private_data`, `test_swapchain_parameters`, backbuffer index, format restrictions).
- `todo_wine` markers are high-signal for current Wine/Windows behavior gaps.
