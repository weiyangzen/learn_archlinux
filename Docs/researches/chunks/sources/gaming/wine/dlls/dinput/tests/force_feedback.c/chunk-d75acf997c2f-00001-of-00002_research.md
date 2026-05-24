## CHUNK Notes — `sources/gaming/wine/dlls/dinput/tests/force_feedback.c` (bytes 0–262144)

### Purpose
This chunk is a large Wine conformance test suite for DirectInput force-feedback and related Windows Gaming Input behavior. It builds virtual HID PID devices, drives `IDirectInputDevice8` / `IDirectInputEffect` APIs, and asserts exact HID I/O sequences plus COM/WinRT observable behavior.

### Important symbols and configuration
- `DIRECTINPUT_VERSION 0x0800`: baseline API target, with many branches for `<0x700`, `>=0x700`, `>=0x800`.
- Dynamic COMBase binding: `pRoGetActivationFactory`, `pRoInitialize`, `pWindowsCreateString`, etc. via `load_combase_functions()`.
- Validation callbacks/helpers:
  - Object/effect enumeration: `check_objects`, `check_effects`, `check_effect_count`, `enum_device_count`.
  - Created effect tracking: `check_no_created_effect_objects`, `check_created_effect_objects`.
  - WinRT async validation: `check_bool_async_`, `check_result_async_`, `await_bool_`, `await_result_`.
- Major test blocks:
  - `check_dinput_devices()`: API/version-specific device enumeration/error behavior.
  - `test_periodic_effect()`, `test_condition_effect()`, `test_constantforce_effect()`: deep parameter validation + expected HID report emission.
  - `test_force_feedback_joystick()`: full 3-axis PID joystick lifecycle (caps, objects, properties, commands, effects).
  - `test_force_feedback_six_axes()` + `test_condition_effect_six_axes()`: 6-axis descriptor mapping and direction/condition handling.
  - `test_device_managed_effect()`: device-managed pool flow (feature reports, block load/free, effect status/state transitions).
  - `test_windows_gaming_input()`: WinRT-facing controller/FF path setup (chunk ends mid-descriptor).
- HID protocol expectations are encoded with many `struct hid_expect` arrays, tied to exact `IOCTL_HID_*`, report IDs, lengths, and payload bytes.

### Dependencies
- DirectInput/Win32: `dinput.h`, `dinputd.h`, COM-style interfaces, HWND/cooperative level, properties (`DIPROP_FFGAIN`, `DIPROP_FFLOAD`, `DIPROP_AUTOCENTER`), FF commands (`DISFFC_*`).
- Wine test infra: `dinput_test.h`, `ok`, `todo_wine`, `winetest_push_context`, registry cleanup helpers.
- HID emulation harness: `wine/hid.h`, `hid_device_start/stop`, `set_hid_expect`, `wait_hid_expect`, `send_hid_input`.
- WinRT/GameInput: `windows.foundation.h`, `windows.gaming.input.h`, `windows.gaming.input.forcefeedback.h`, async interfaces and event handlers.

### Integration role
This file acts as a protocol-level regression shield between:
1. Wine’s DirectInput implementation,
2. Wine HID/PID translation layer,
3. WinRT Gaming Input force-feedback surface.
It verifies both high-level HRESULT contracts and low-level byte-accurate HID behavior across multiple API generations.

### Risks and fragility points
- High brittleness: exact byte-order/report expectations can fail with harmless internal changes.
- Many `todo_wine` assertions indicate known gaps vs native Windows; behavior drift is expected.
- Version-gated branches (`<0x700`, `0x700`, `0x800`) are easy to regress unevenly.
- Async timing-sensitive paths (`wait_hid_expect`, event waits) may be flaky under slow CI.
- Complex descriptor/object ordering assumptions (axes/button offsets, collection instance mapping) can break with parser changes.

### Study notes
- Treat this as a mapping reference from DirectInput semantics to HID PID reports (excellent for debugging FF regressions).
- The strongest “ground truth” in this chunk is the `hid_expect` payloads for effect create/update/start/stop/unload and device commands.
- The chunk ends in the middle of `test_windows_gaming_input()` HID descriptor; remaining WinRT coverage details are in chunk 2.
