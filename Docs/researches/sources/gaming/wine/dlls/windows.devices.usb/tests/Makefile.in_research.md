# Research: sources/gaming/wine/dlls/windows.devices.usb/tests/Makefile.in

Source group: `group-019660-88e24e92d8ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windows.devices.usb/tests/Makefile.in`

**Purpose**
- Declares the Wine test module build inputs for `windows.devices.usb` tests.

**Important symbols/configuration**
- `TESTDLL = windows.devices.usb.dll`: binds tests to the target DLL’s test container.
- `IMPORTS = combase`: links COM base support needed by WinRT/COM activation paths in tests.
- `SOURCES = usb.c`: single test source file for this module.

**Dependencies**
- Build-time dependency on Wine test infrastructure and `combase`.
- Runtime behavior is defined entirely by `usb.c`.

**Integration role**
- Minimal wiring layer that ensures `usb.c` is compiled and executed under Wine’s test runner for this DLL.

**Risks**
- Very low complexity, but incorrect import list could cause COM/WinRT activation failures at link/runtime.

**Study notes**
- Good entry point for understanding test scope: only one test file currently drives all USB WinRT checks in this directory.

---

## FILE: `sources/gaming/wine/dlls/windows.devices.usb/tests/usb.c`

**Purpose**
- Validates WinRT activation and static API behavior for `Windows.Devices.Usb.UsbDevice`, specifically `IUsbDeviceStatics::GetDeviceSelectorVidPidOnly`.

**Important symbols/configuration**
- `check_interface_()` helper: verifies `QueryInterface` support and releases returned interface.
- `test_UsbDevicesStatics()`:
- Activates runtime class `"Windows.Devices.Usb.UsbDevice"` via `RoGetActivationFactory`.
- Accepts `REGDB_E_CLASSNOTREG` as skip condition (`win_skip`), preventing false failures when runtime class is unavailable.
- Checks factory supports `IUnknown`, `IInspectable`, `IAgileObject`.
- Queries `IID_IUsbDeviceStatics`.
- Verifies `GetDeviceSelectorVidPidOnly(..., NULL)` returns `E_INVALIDARG`.
- Verifies produced selector string matches expected format for normal and signed-edge-case VID/PID values.
- `START_TEST(usb)`:
- Calls `RoInitialize(RO_INIT_MULTITHREADED)`, runs test, then `RoUninitialize()`.

**Dependencies**
- WinRT/COM APIs: `RoInitialize`, `RoGetActivationFactory`, `IActivationFactory`, `IInspectable`.
- HSTRING APIs: `WindowsCreateString`, `WindowsDeleteString`, `WindowsCompareStringOrdinal`.
- Generated WinRT headers: `windows.foundation.h`, `windows.devices.usb.h`.
- Wine test macros/utilities: `ok`, `win_skip`, `broken`, `debugstr_hstring`.

**Integration role**
- Acts as conformance/behavior test for Wine’s implementation of `windows.devices.usb` WinRT static functionality and COM interface exposure.
- Confirms selector string generation logic and argument validation align with expected Windows semantics.

**Risks**
- Reference-count assertions (`Release` expecting `2` then `1`) are brittle and implementation-detail-sensitive.
- Buffer sizing (`WCHAR buffer[254 + 20]`) depends on assumed maximum formatted length; currently likely safe but easy to regress if format changes.
- Test assumes exact selector text formatting; small upstream formatting differences can fail tests even if functionally equivalent.
- Uses signed casts of `UINT32` values to compare textual output; portability/semantic assumptions should be watched.

**Study notes**
- This test is a strong indicator that Wine models VID/PID values as 32-bit integers rendered via signed `%d` formatting in the selector string.
- Skip-on-unregistered behavior indicates environments without USB runtime class support are expected in CI or partial implementations.

