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
