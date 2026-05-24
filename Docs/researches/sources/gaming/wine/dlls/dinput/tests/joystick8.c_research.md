# Research: sources/gaming/wine/dlls/dinput/tests/joystick8.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/dinput/tests/joystick8.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/dinput/tests/joystick8.c/chunk-386343df9e6a-00001-of-00002_research.md` |
| 2 | 262144-302253 | `Docs/researches/chunks/sources/gaming/wine/dlls/dinput/tests/joystick8.c/chunk-386343df9e6a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-386343df9e6a-00001-of-00002`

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

### Chunk 2: `chunk-386343df9e6a-00002-of-00002`

## CHUNK Notes: `sources/gaming/wine/dlls/dinput/tests/joystick8.c` (bytes `262144-302253`)

### Purpose
This chunk is the tail of Wine’s DirectInput joystick test suite, focused on:
- Raw Input delivery behavior across input vs non-input desktops.
- Stability/refresh semantics of `guidInstance` for HID joystick devices.
- Assignment and persistence of `DIPROP_JOYSTICKID`, including registry-driven overrides and edge cases.

### Important symbols and configuration
- `test_rawinput_desktop(path, input)`: Verifies `WM_INPUT` reception with `RIDEV_INPUTSINK`; expects events only on input desktops.
- `test_rawinput_desktop_thread(...)`: Worker path (partially shown) that switches desktops and validates raw HID packet headers and sizes.
- `find_test_device_instances(...)`: Collects `guidInstance` values for devices matching `EXPECT_VIDPID`.
- `check_device_hid_serial_(...)`: Maps DirectInput device -> HID path (`DIPROP_GUIDANDPATH`) -> HID serial via `HidD_GetSerialNumberString`, used as identity oracle.
- `test_joystick_instance_guid(version)`: Exercises cache invalidation, registry cleanup effects, unplug/replug behavior, and GUID reassignment rules.
- `check_device_joystick_id_(...)`: Validates `DIPROP_JOYSTICKID`.
- `find_registry_key_for_guid_instance(...)` / `set_joystick_id_for_guid_instance(...)`: Locate and mutate per-device DirectInput calibration keys under `HKCU\System\CurrentControlSet\Control\MediaProperties\PrivateProperties\DirectInput`.
- `test_joystick_id(version)`: Covers initial ID assignment, persistence across topology changes, collisions, out-of-range handling, and >16-device behavior.
- `START_TEST(joystick8)`: Entry point dispatches special subprocess mode (`test_rawinput_desktop`) or runs full suite across dinput versions `0x500`, `0x700`, `0x800`.

### Dependencies
- Win32 APIs: desktop/window/threading (`CreateThread`, `SwitchDesktop`, `SetThreadDesktop`, `CreateWindowW`), sync primitives (semaphores), file I/O, registry APIs.
- Raw Input APIs: `RegisterRawInputDevices`, `RAWINPUT`, `RIM_TYPEHID`.
- HID APIs: `HidD_GetSerialNumberString`, HID descriptor/config helpers from test harness.
- DirectInput COM interfaces and properties (`IDirectInputDevice8`, `DIPROP_GUIDANDPATH`, `DIPROP_JOYSTICKID`).
- Test harness utilities/macros: `ok`, `todo_wine_if`, `winetest_push_context`, `cleanup_registry_keys`, `hid_device_start/stop`, `dinput_create/_enum/_create_device/_release`.

### Integration role
- Acts as behavioral compatibility contract for Wine’s `dinput` against Windows quirks:
- Validates module-local cache behavior across DirectInput versions.
- Confirms when enumeration refreshes are triggered (explicit `EnumDevices`, unknown GUID opens).
- Guards registry interaction semantics for joystick IDs and their nontrivial collision/reassignment behavior.

### Risks and edge cases highlighted
- Desktop context sensitivity: non-input desktops should not receive `WM_INPUT`.
- Cache correctness risks: stale `guidInstance` mapping after registry cleanup/unplug events.
- Version-specific divergence: `0x800` path has distinct `DIERR_DEVICENOTREG` expectation in one cache-sharing scenario.
- Registry coupling: joystick IDs are only reloaded after `EnumDevices`; direct registry edits do not immediately affect active mappings.
- ID space limits: IDs above 15 clamp/reset behavior; devices at index >=16 get fixed ID 17 behavior.
- Reassignment subtleties: unplug/replug can preserve/shift GUID↔device and joystick ID associations in non-intuitive ways.

### Study notes
- Identity model in these tests relies on HID serial strings, not only GUIDs.
- `EnumDevices()` is the primary synchronization point for rebuilding internal device/ID state.
- Opening unknown instance/product GUIDs appears to force internal refresh paths.
- `DIPROP_JOYSTICKID` behavior is partly historical/undocumented; comments link GUID arithmetic (`GUID_Joystick` range) to practical ID limits.
