# Research: sources/gaming/wine/dlls/dxcore/tests/Makefile.in

Source group: `group-018812-4b39dc22fa3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dxcore/tests/Makefile.in`

- **Purpose**: Declares the Wine test module build for DXCore tests.
- **Important configuration**
  - `TESTDLL = dxcore.dll`: binds this test binary to the `dxcore` test target.
  - `IMPORTS = user32 uuid`: links Win32 display APIs (`user32`) and GUID/COM identity support (`uuid`).
  - `SOURCES = dxcore.c`: single test source file.
- **Dependencies**: Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`) plus runtime availability of `dxcore.dll`.
- **Integration role**: Entry point in Wine’s test harness for validating DXCore COM/object behavior and property retrieval against Windows behavior.
- **Risks**
  - Minimal build-file risk, but test execution depends on platform/display environment and installed `dxcore.dll`.
- **Study notes**
  - This file is purely declarative; all behavioral expectations live in `dxcore.c`.

## `sources/gaming/wine/dlls/dxcore/tests/dxcore.c`

- **Purpose**: Conformance/regression tests for DXCore adapter factory, adapter lists, adapter property APIs, and LUID-based adapter lookup.
- **Important symbols and behaviors**
  - `pDXCoreCreateAdapterFactory`: dynamically resolved function pointer from `dxcore.dll`.
  - `check_interface_()`: reusable COM `QueryInterface` assertion helper.
  - `is_any_display_available()`: guards tests with `EnumDisplayDevicesW`; avoids running when no display exists.
  - `test_DXCoreCreateAdapterFactory()`: validates argument handling (`E_POINTER`, `E_INVALIDARG`, `E_NOINTERFACE`), interface support matrix, instance identity/refcount behavior, adapter list creation, adapter retrieval semantics.
  - `test_GetProperty()`: validates `GetProperty` and `GetPropertySize` for `InstanceLuid`, `HardwareID`, `IsHardware`, `DriverDescription`, `DriverVersion`; checks buffer-size/error contracts and selected content expectations.
  - `test_GetAdapterByLuid()`: ensures adapters can be retrieved from factory by `InstanceLuid`.
  - `START_TEST(dxcore)`: runtime gating (DLL load, proc lookup, display presence), then executes test suite.
- **Dependencies**
  - Headers: `dxcore.h`, `initguid.h`, `wine/test.h`.
  - Win32/COM: `LoadLibraryA`, `GetProcAddress`, `EnumDisplayDevicesW`, `IUnknown` patterns.
  - DXCore interfaces: `IDXCoreAdapterFactory`, `IDXCoreAdapterList`, `IDXCoreAdapter`.
- **Integration role**
  - Acts as executable spec for Wine’s DXCore implementation compatibility versus Windows, including known-version quirks via `broken(...)` and implementation gaps via `todo_wine`.
- **Risks and fragility**
  - Environment-sensitive: skips when no display; may hide regressions in headless CI.
  - Version variance: explicit `broken(...)` for Windows 10 1909 means behavior differs by host OS.
  - Refcount assertions (`todo_wine`) indicate unstable or currently non-matching lifetime behavior.
  - Hard-coded error expectations can break if native behavior evolves.
- **Study notes**
  - Good file to map expected HRESULT contracts per API.
  - The property-size and undersized-buffer checks are especially useful for validating edge-case parity.
  - Dynamic loading pattern shows tests are optionalized for platforms lacking DXCore exports.

