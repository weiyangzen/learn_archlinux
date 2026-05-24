# Research: sources/gaming/wine/dlls/dxgi/tests/dxgi.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/dxgi/tests/dxgi.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/dxgi/tests/dxgi.c/chunk-f2930af844ad-00001-of-00002_research.md` |
| 2 | 262144-383220 | `Docs/researches/chunks/sources/gaming/wine/dlls/dxgi/tests/dxgi.c/chunk-f2930af844ad-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f2930af844ad-00001-of-00002`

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

### Chunk 2: `chunk-f2930af844ad-00002-of-00002`

## CHUNK Notes — `sources/gaming/wine/dlls/dxgi/tests/dxgi.c` (bytes 262144–383220)

### Purpose
This chunk is the heavy behavioral test coverage for DXGI runtime edge-cases, especially around:
- Output/monitor state transitions (attach/detach, fullscreen/windowed, mode restoration).
- Swapchain interaction with window messages/styles and present semantics.
- Newer DXGI interface features (`IDXGIFactory5`, `IDXGISwapChain2/3`, `IDXGIAdapter3`).
- Cross-path parity between D3D10 and D3D12 backends.

It also contains the `START_TEST(dxgi)` tail that wires test scheduling and execution modes.

### Important symbols and configuration
- Message expectation harness:
  - `struct message`, `expect_no_messages`, `expect_messages`, `expect_messages_broken`
  - `test_wndproc()` validates exact Win32 message sequences and nested fullscreen-call behavior.
- Fullscreen/window tests:
  - `test_swapchain_window_messages()`, `test_swapchain_window_styles()`, `test_window_association()`
  - Uses expected message arrays (`enter_fullscreen_messages`, Vista variant, etc.).
- Ownership/driver-facing tests:
  - `test_output_ownership()` uses `D3DKMTCheckVidPnExclusiveOwnership`, `D3DKMTOpenAdapterFromGdiDisplayName`, `D3DKMTCloseAdapter`.
- Mode and display state tests:
  - `test_mode_change()` and cursor clipping paths mutate global display state via `ChangeDisplaySettings(W/ExW)`.
- Feature/API version gates:
  - `test_factory_check_feature_support()` (`IDXGIFactory5_CheckFeatureSupport`)
  - `test_frame_latency_event()` (`IDXGIFactory2`/`IDXGISwapChain2`, waitable object flag)
  - `test_colour_space_support()` (`IDXGISwapChain3`)
  - `test_video_memory_budget_notification()` (`IDXGIAdapter3`)
- Resource/surface semantics:
  - `test_subresource_surface()` validates `IDXGIResource1_CreateSubresourceSurface()` and `IDXGISurface2_GetResource()` behavior across buffer/1D/2D/3D resources.
- Runtime toggles in `START_TEST`:
  - CLI flags: `--validate`, `--warp`, `--adapter <idx>`, `--single`
  - Env: `WINETEST_NO_MT_D3D`
  - `use_mt` disabled on 32-bit Wine due to VA pressure note.

### Dependencies
- Win32 APIs: window/class lifecycle, message queue, display settings, cursor clipping, events, waits.
- DXGI COM interfaces across generations: `IDXGIFactory`..`IDXGIFactory5`, `IDXGIAdapter`..`IDXGIAdapter3`, `IDXGIOutput`, `IDXGISwapChain`..`IDXGISwapChain3`.
- D3D paths:
  - D3D10 device for broad legacy coverage.
  - D3D12 device/queue/fence for flip-model and present synchronization semantics.
- Dynamically loaded entry points:
  - `CreateDXGIFactory1/2`, `D3D11CreateDevice`, `D3D12CreateDevice`, `D3D12GetDebugInterface`, D3DKMT helpers from `gdi32`.

### Integration role
- This chunk is the conformance/compatibility backbone for Wine DXGI behavior.
- It explicitly documents expected Windows quirks via `broken()`, `todo_wine`, `flaky`, `win_skip`, and OS/testbot conditionals.
- `run_on_d3d10()` and `run_on_d3d12()` wrappers enforce same behavioral suite across API generations, then `START_TEST` orchestrates parallel-safe queued tests vs serialized fullscreen-sensitive tests.

### Risks and fragile areas
- High environmental sensitivity:
  - Requires actual outputs/monitor modes; multi-monitor branches can skip or behave differently.
  - Fullscreen and mode-switch tests are timing/driver dependent.
- Global side effects:
  - Frequent display mode mutation and fullscreen transitions; cleanup paths must succeed to avoid polluting host session.
- Platform variance:
  - Many assertions already tolerate Win7/Win10/WARP/testbot differences; still prone to flaky failures.
- Synchronization assumptions:
  - Waitable-object and present-count timing differs between D3D10-like and D3D12 queue/fence execution; regression risk if backend scheduling changes.

### Study notes
- For DXGI implementation work, prioritize these hotspots:
  1. Fullscreen transition correctness (`SetFullscreenState`, window style/message order).
  2. Output ownership semantics (`TakeOwnership`, VidPn exclusive ownership mapping).
  3. Frame-latency waitable object contract (`GetFrameLatencyWaitableObject`, `Set/GetMaximumFrameLatency`).
  4. Subresource surface interface/metadata correctness (`GetDesc`, `Map` pitch, subresource index tracking).
- The chunk provides many “de facto Windows behavior” comments that are more reliable than formal docs for edge conditions.
