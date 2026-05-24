# Research: sources/gaming/wine/dlls/windows.perception.stub/tests/perception.c

Source group: `group-019688-daa3d737f361`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/windows.perception.stub/tests/Makefile.in`

- **Purpose:** Declares the Wine test module for `windows.perception.stub` runtime behavior tests.
- **Important configuration:**
  - `TESTDLL = windows.perception.stub.dll` ties tests to that DLL target.
  - `IMPORTS = combase user32` pulls COM/WinRT base + window/message APIs needed by tests.
  - `SOURCES = perception.c` sets the single test source file.
- **Integration role:** Hooks this test into Wine’s test build system so `perception.c` is compiled and run in the DLL’s test suite.
- **Risks/notes:** Minimal file; main risk is dependency drift (if `perception.c` starts using other libs, `IMPORTS` must be updated).

### FILE: `sources/gaming/wine/dlls/windows.perception.stub/tests/perception.c`

- **Purpose:** Validates WinRT Perception/Holographic stub behavior against Windows-observed semantics, including interface availability, error codes, async completion, and refcount patterns.
- **Important symbols/configuration:**
  - `check_interface()` helper checks `QueryInterface` support with optional `broken()` allowance.
  - `flush_events()` and `create_foreground_window()` manage message pumping + foreground/window-state preconditions for interop tests.
  - `test_ObserverStatics()` checks `SpatialSurfaceObserver` activation and `ISpatialSurfaceObserverStatics2::IsSupported` behavior.
  - `test_HolographicSpaceStatics()` checks `HolographicSpace` statics/interops (`IHolographicSpaceStatics2/3`, `IHolographicSpaceInterop::CreateForWindow`, adapter/device calls, visibility-dependent behavior).
  - Async handler implementation (`struct status_async_handler`, vtbl methods, `status_async_handler_create`) models COM callback object for `IAsyncOperation<SpatialPerceptionAccessStatus>`.
  - `test_SpatialAnchorExporter()` validates `RequestAccessAsync`, completion callback flow, result/status values, and `IAsyncInfo` metadata.
  - `START_TEST(perception)` initializes WinRT via `RoInitialize(RO_INIT_MULTITHREADED)`, runs tests, then `RoUninitialize()`.
- **Dependencies:**
  - WinRT/COM headers: `roapi.h`, `windows.foundation.h`, `windows.perception.spatial.surfaces.h`, `windows.graphics.holographic.h`, `holographicspaceinterop.h`.
  - Win32 APIs: windowing, monitor APIs, message loop, events.
  - Wine test framework: `ok`, `todo_wine`, `win_skip`, `broken`.
- **Integration role:** Acts as behavioral contract tests for Wine’s `windows.perception.stub` implementation across Windows-version quirks (e.g., Win1607/1703 differences).
- **Risks:**
  - Environment-sensitive behavior (OS version, registration presence, window focus rules) can cause skips or brittle outcomes.
  - Timing/synchronization variability (`WaitForSingleObject(INFINITE)`, immediate vs delayed async completion).
  - Strict refcount/value assertions (`ref == 1/2`, `id == 1`) may break if implementation details change while still functionally correct.
- **Study notes:**
  - Good reference for Wine style when encoding cross-version expectations with `broken()`/`todo_wine`.
  - Demonstrates canonical COM callback object construction in C (QI/AddRef/Release/Invoke + `CONTAINING_RECORD`).
  - Shows practical WinRT activation-factory test pattern: `WindowsCreateString` -> `RoGetActivationFactory` -> interface probes -> cleanup.

