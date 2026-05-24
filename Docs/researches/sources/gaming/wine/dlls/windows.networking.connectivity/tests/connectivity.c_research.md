# Research: sources/gaming/wine/dlls/windows.networking.connectivity/tests/connectivity.c

Source group: `group-019684-4b4b919b670f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windows.networking.connectivity/tests/Makefile.in`
- **Purpose**: Declares the Wine test module for `windows.networking.connectivity.dll`.
- **Important config**:
  - `TESTDLL = windows.networking.connectivity.dll`
  - `IMPORTS = combase` (COM/WinRT base dependency)
  - `SOURCES = connectivity.c`
- **Dependencies**: Wine test build system + `combase`.
- **Integration role**: Wires this test source into Wine’s DLL test harness so connectivity API behavior is validated during test runs.
- **Risks**: Minimal file-level risk; correctness depends on `connectivity.c` and runtime environment.

## FILE: `sources/gaming/wine/dlls/windows.networking.connectivity/tests/connectivity.c`
- **Purpose**: End-to-end behavioral test for WinRT `Windows.Networking.Connectivity.NetworkInformation`, cross-checked against COM `INetworkListManager`.
- **Important symbols/configuration**:
  - `check_interface_()`: helper asserting `QueryInterface` success for expected interfaces.
  - `test_NetworkInformationStatics()`: main scenario test.
  - `START_TEST(connectivity)`: initializes WinRT (`RoInitialize(RO_INIT_MULTITHREADED)`), runs test, uninitializes.
  - Runtime class name: `L"Windows.Networking.Connectivity.NetworkInformation"`.
- **Key checks performed**:
  - Activates runtime class via `RoGetActivationFactory`.
  - Verifies factory supports `IUnknown`, `IInspectable`, `IAgileObject`.
  - Obtains `INetworkInformationStatics`, calls `GetInternetConnectionProfile`.
  - Compares WinRT connectivity level with `INetworkListManager::GetConnectivity()` (`NLM_CONNECTIVITY_*` flags).
  - Validates error handling (`E_POINTER` on null out param).
  - Validates COM identity/pointer relationships across `IConnectionProfile`/`IConnectionProfile2`.
  - Includes `todo_wine` for a known interface identity mismatch expectation (`IAgileObject` pointer inequality).
- **Dependencies**:
  - WinRT/COM APIs: `roapi.h`, `windows.foundation.h`, `windows.networking.connectivity.h`.
  - Network List Manager: `netlistmgr.h`.
  - String/runtime helpers: `WindowsCreateString`, `WindowsDeleteString`.
  - Wine test framework: `wine/test.h`.
- **Integration role**: Serves as executable spec/regression guard for Wine’s `windows.networking.connectivity` implementation and COM/WinRT interop semantics.
- **Risks/fragility**:
  - Environment-dependent: skips when runtime class is unregistered (`REGDB_E_CLASSNOTREG`) or no internet.
  - Timing/race sensitivity: allows transient disconnect HRESULT `0x8007023e` after profile acquisition.
  - Reference-count assertions (`ref == 2`, `ref == 1`) are implementation-sensitive and may be brittle if lifetime internals change.
- **Study notes**:
  - Good example of validating WinRT API results against legacy COM system state.
  - Demonstrates identity rules: same underlying object should yield equal `IUnknown`/`IInspectable` pointers across interfaces.
  - Captures Wine compatibility gaps explicitly via `todo_wine` rather than hard-failing.

