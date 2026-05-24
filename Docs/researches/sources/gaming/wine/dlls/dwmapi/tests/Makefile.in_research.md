# Research: sources/gaming/wine/dlls/dwmapi/tests/Makefile.in

Source group: `group-018800-7aa1cd622411`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/dwmapi/tests/Makefile.in`

- **Purpose:** Declares the Wine test module build for `dwmapi` tests.
- **Important symbols/configuration:**
- `TESTDLL = dwmapi.dll` ties this test binary to the `dwmapi` test target.
- `IMPORTS = dwmapi user32` links against DWM API and User32 APIs used by tests.
- `SOURCES = dwmapi.c` makes this a single-source test unit.
- **Dependencies:** Wine build/test system + imported DLL interfaces (`dwmapi`, `user32`).
- **Integration role:** Entry point for compiling this conformance test into Wine’s test suite.
- **Risks:** Minimal; dependency drift occurs if `dwmapi.c` starts using APIs from additional DLLs without updating `IMPORTS`.
- **Study notes:** Useful as the authoritative dependency manifest when adding new tests or debugging link/runtime resolution issues.

### FILE: `sources/gaming/wine/dlls/dwmapi/tests/dwmapi.c`

- **Purpose:** Conformance tests for selected `dwmapi` behaviors, especially argument validation, composition-dependent behavior, timing info correctness, window attribute semantics, DPI interaction, and `DwmFlush` APC behavior.
- **Important symbols/configuration:**
- `test_DwmIsCompositionEnabled()` checks null-pointer invalid arg and normal success path (`BOOL` out param must become `TRUE`/`FALSE`).
- `test_DwmGetCompositionTimingInfo()` validates:
  - `NULL` args -> `E_INVALIDARG`
  - wrong `cbSize` -> `MILERR_MISMATCHED_SIZE`
  - refresh/compose rates match current display frequency
  - `qpcRefreshPeriod` equals `QueryPerformanceFrequency/display_frequency` with a `broken()` allowance for Win10 v1507 behavior.
- `test_DWMWA_EXTENDED_FRAME_BOUNDS()` validates `DwmGetWindowAttribute` for:
  - invalid handles/buffers (`E_HANDLE`, `E_NOT_SUFFICIENT_BUFFER`, `E_INVALIDARG`)
  - top-level vs child window handling
  - returned frame bounds contained by window rect
  - DPI-awareness-context invariance of extended frame bounds.
- `test_DwmFlush()` uses APC (`QueueUserAPC`, `SleepEx`) to assert `DwmFlush()` does not dispatch queued APCs.
- `START_TEST(dwmapi)` registers and runs all tests.
- **Dependencies:**
- Headers: `dwmapi.h`, `wine/test.h`.
- Win32 APIs: window creation/destruction, display mode query, performance counters, APC APIs, optional `SetThreadDpiAwarenessContext` loaded dynamically from `user32`.
- Runtime dependency on desktop composition state (DWM enabled).
- **Integration role:** Guards Wine’s `dwmapi` implementation against Windows-observed behavior regressions, including edge/error contracts.
- **Risks:**
- Environment sensitivity: tests skip when DWM is disabled.
- Timing/display assumptions may vary across OS versions, GPUs, VMs, and remote sessions.
- DPI test is conditional on API availability; older systems won’t exercise that branch.
- **Study notes:**
- Good reference for expected HRESULTs and struct-size contract handling in `dwmapi`.
- The explicit `broken()` clause documents known legacy Windows divergence and should be preserved/updated carefully when behavior baselines change.


