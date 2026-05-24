## `sources/gaming/wine/dlls/dinput/tests/joystick8.c` (CHUNK `00001/00002`)

### Purpose
- Large Wine conformance test suite for DirectInput joystick/game controller behavior, focused on HID-backed virtual devices.
- Validates API contracts across DirectInput generations (`< 0x0800` vs `0x0800`), including error codes, object enumeration, data formats, properties, acquisition semantics, buffering, and action mapping.
- Also verifies interoperability layers: WinMM joystick API (`joyGet*`), Raw Input (`WM_INPUT` / `GetRawInputData` / `GetRawInputBuffer`), Windows.Gaming.Input WinRT interfaces, and `gameinput.dll` availability.

### Important symbols and configuration
- Global setup:
  - `DIRECTINPUT_VERSION 0x0800`
  - custom GUIDs: `GUID_action_mapping_1`, `GUID_action_mapping_2`, `GUID_map_other_device`
  - dynamic COM/WinRT imports from `combase.dll` (`RoGetActivationFactory`, `RoInitialize`, HSTRING helpers)
- Core helpers:
  - `run_in_desktop_()` runs child tests on alternate desktop / input desktop.
  - Comparison helpers: `check_object_`, `check_objects`, `check_effects`, `check_diactionw_`, `check_diactionformatw_`.
  - Version abstraction: `struct dinput`, `dinput_create/release/enum/create_device`.
- Major test entry points in this chunk:
  - `check_dinput_devices()`
  - `test_action_map()`
  - `test_simple_joystick(version)`
  - `test_device_types(version)`
  - `test_many_axes_joystick()`
  - `test_driving_wheel_axes()`
  - `test_winmm_joystick()`
  - `test_windows_gaming_input()`
  - `test_game_input()`
  - `test_rawinput(argv)` and partial `test_rawinput_desktop_thread()`
- HID report descriptors are defined inline per scenario; tests inject reports via `send_hid_input()` and assert translated states/events.
- Uses many `todo_wine` / `broken(...)` guards to encode known Wine-vs-Windows deltas and platform quirks.

### Dependencies
- DirectInput/Win32: `dinput.h`, `dinputd.h`, `devguid.h`, `mmsystem.h`, raw input APIs, desktop/window APIs.
- Wine test infra + HID harness: `dinput_test.h`, `wine/hid.h` (`hid_device_start/stop`, synthetic IOCTL report injection, registry cleanup).
- WinRT/WGI: `windows.foundation.h`, `windows.gaming.input.h`, COM activation via `combase`.
- Optional `gameinput.h` + runtime `gameinput.dll`.

### Integration role
- Acts as regression/specification anchor for Wine input stack:
  - HID parsing -> DirectInput object model (`DIDEVICEOBJECTINSTANCEW`)
  - property semantics (`DIPROP_*`) and per-version behavior
  - action-map persistence and mapping behavior (`BuildActionMap` / `SetActionMap`)
  - buffering and eventing (`GetDeviceData`, notification events, acquire timing)
  - cross-subsystem consistency with WinMM, RawInput, and WinRT game controller APIs.
- Encodes expected Windows behavior that Wine should match, including failure codes and edge cases.

### Risks and fragile areas
- Highly timing-sensitive paths (`WaitForSingleObject`, async acquire, sleeps) can be flaky on slow/loaded environments.
- Many expectations are version- and platform-conditional; small backend changes can cascade into many failures.
- HID descriptor complexity is high; axis/type inference and object ordering are easy regression points.
- Desktop/input-desktop switching and child process orchestration are environment-sensitive.
- Chunk ends mid-function (`test_rawinput_desktop_thread`), so full control flow/cleanup guarantees are not visible here.

### Study notes
- Read this file as contract tests, not implementation; expected values document Windows behavior.
- For debugging failures, map by domain:
  - enumeration/type classification (`check_dinput_devices`, `test_device_types`)
  - state translation/calibration/range (`test_simple_joystick`)
  - data format/object mapping (`test_many_axes_joystick`, `test_driving_wheel_axes`)
  - API bridge behavior (WinMM/WGI/RawInput).
- Pay attention to `todo_wine` blocks first; they highlight known compatibility gaps and likely future work items.

