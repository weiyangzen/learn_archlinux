# Research: sources/gaming/wine/dlls/windows.devices.radios/tests/Makefile.in

Source group: `group-019658-fde39b866aca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windows.devices.radios/tests/Makefile.in`

- **Purpose**: Declares the Wine test module for `windows.devices.radios` and its source list.
- **Important symbols/configuration**:
  - `TESTDLL = windows.devices.radios.dll`: binds tests to this DLL target.
  - `IMPORTS = combase`: links against COM/WinRT base APIs used by tests.
  - `SOURCES = radios.c`: single test source file in this unit.
- **Dependencies**: Build-time dependency on Wine test infrastructure and `combase` import library.
- **Integration role**: Entry point for Wine’s test build system to compile/register the `radios.c` test under the radios DLL test suite.
- **Risks**:
  - Minimal file; primary risk is drift if `radios.c` starts requiring extra imports but `IMPORTS` is not updated.
- **Study notes**:
  - This file is purely wiring; behavioral coverage lives entirely in `radios.c`.

## FILE: `sources/gaming/wine/dlls/windows.devices.radios/tests/radios.c`

- **Purpose**: WinRT conformance-style test for `Windows.Devices.Radios.Radio` static API, especially `IRadioStatics::GetRadiosAsync` and async object behavior.
- **Important symbols/configuration**:
  - `load_combase_functions()`: dynamically resolves `WindowsDeleteString` / `WindowsGetStringRawBuffer`; skips tests if unavailable.
  - `check_interface_()`: validates `QueryInterface` support for expected COM/WinRT interfaces.
  - `check_runtimeclass_()`: checks runtime class name via `IInspectable_GetRuntimeClassName` (contains `todo_wine`).
  - `check_vectorview_radio_async_()`: validates `IAsyncInfo` state (`Id`, `Status`, `ErrorCode`) and `GetResults()` behavior across statuses.
  - `vectorview_radio_async_handler`: custom `IAsyncOperationCompletedHandler_IVectorView_Radio` test callback with event signaling.
  - `test_RadioStatics()`: main scenario test for activation factory retrieval, async completion handler semantics, cancel/close transitions.
  - `START_TEST(radios)`: initializes WinRT (`RoInitialize(RO_INIT_MULTITHREADED)`), runs test, uninitializes.
- **Dependencies**:
  - WinRT/COM APIs: `roapi.h`, `windows.foundation.h`, `windows.devices.radios.h`, `IActivationFactory`, `IRadioStatics`, `IAsyncInfo`.
  - Windows string APIs (`HSTRING`) via `combase`.
  - Wine test framework macros (`ok`, `win_skip`, `todo_wine`, `broken`).
  - Kernel sync primitives (`CreateEventW`, `WaitForSingleObject`).
- **Integration role**:
  - Verifies Wine implementation contract for WinRT radios async enumeration.
  - Encodes expected platform quirks using `broken(...)` and `todo_wine` markers, helping track parity gaps with Windows.
- **Risks**:
  - **Timing fragility**: waits 1000 ms for async completion; slow environments may intermittently fail.
  - **Behavioral assumptions**: expects specific async `Id` (`1`) and post-`Close` illegal-call behavior (`status` treated as `4` sentinel), which may vary by implementation details.
  - **Intentional tolerated divergence**: `todo_wine_if`/`broken` allow known mismatches; can hide regressions if not revisited.
  - **Reference/lifetime simplification**: handler `AddRef`/`Release` are stubbed constants; fine for test-local use but non-general COM semantics.
- **Study notes**:
  - Good reference for WinRT async test patterns in Wine: interface probing, completion delegate wiring, and state machine checks.
  - Key expected flow here: activation succeeds (or class-not-registered skip) -> `GetRadiosAsync` returns operation -> completion callback fires once with `Completed` -> second handler assignment rejected -> `Cancel` after completion still returns `S_OK` -> `Close` moves object to illegal-call state for info access.

