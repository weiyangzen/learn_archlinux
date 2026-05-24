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
