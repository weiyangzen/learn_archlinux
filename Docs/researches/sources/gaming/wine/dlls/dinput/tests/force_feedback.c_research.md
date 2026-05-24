# Research: sources/gaming/wine/dlls/dinput/tests/force_feedback.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/dinput/tests/force_feedback.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/dinput/tests/force_feedback.c/chunk-d75acf997c2f-00001-of-00002_research.md` |
| 2 | 262144-326837 | `Docs/researches/chunks/sources/gaming/wine/dlls/dinput/tests/force_feedback.c/chunk-d75acf997c2f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d75acf997c2f-00001-of-00002`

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

### Chunk 2: `chunk-d75acf997c2f-00002-of-00002`

## `sources/gaming/wine/dlls/dinput/tests/force_feedback.c` (CHUNK `chunk-d75acf997c2f-00002-of-00002`)

### Purpose
This chunk is the Windows.Gaming.Input + HID PID force-feedback conformance path of the Wine DirectInput test file. It verifies that WinRT force-feedback objects translate into the expected HID feature/output reports and async behaviors.

### Important Symbols / Configuration
- HID PID report descriptor tail defines key report groups and IDs:
  - `REPORT_ID 5`: block free (`PID_USAGE_BLOCK_FREE_REPORT`)
  - `REPORT_ID 6`: device gain
  - `REPORT_ID 7`: set periodic
  - `REPORT_ID 8`: set envelope
  - `REPORT_ID 9`: set constant force
  - `REPORT_ID 10`: set ramp force
  - Feature reports include pool (`ID 1`), create effect (`ID 2`), block load (`ID 3`)
- `hid_device_desc desc`:
  - `use_report_id = TRUE`
  - caps: input 6 bytes, output 18 bytes, feature 5 bytes
- Large `expect_*` tables (`struct hid_expect`) encode exact IOCTL transactions (`GET_FEATURE`, `SET_FEATURE`, `WRITE_REPORT`) and expected payload bytes for:
  - acquire/reset/enable/disable/pause/resume/stop
  - periodic/condition/constant/ramp creation and unload
  - negative-direction and infinite-duration variants
- WinRT runtime classes/constants:
  - `RawGameController`, `ForceFeedbackMotor`,
  - `PeriodicForceEffect`, `ConditionForceEffect`, `ConstantForceEffect`, `RampForceEffect`
- Test vectors/params:
  - `TimeSpan` values (delay/attack/release/duration/infinite)
  - `Vector3 direction` and `end_direction`

### Dependencies
- WinRT COM APIs: `RoInitialize`, `RoGetActivationFactory`, `WindowsCreateString`, async interfaces (`IAsyncOperation_*`, `IAsyncInfo`)
- Windows.Gaming.Input interfaces (`IRawGameController*`, `IForceFeedbackMotor*`, effect factories/interfaces)
- DirectInput (`IDirectInputDevice8`, `DIPROP_GUIDANDPATH`) to open underlying HID path
- HID test harness helpers: `hid_device_start/stop`, `set_hid_expect`, `wait_hid_expect`, `await_result`, `check_*_async`
- Registry/setup helpers: `cleanup_registry_keys`, bus/device init in `START_TEST`

### Integration Role
- Implements `test_windows_gaming_input()` flow (appears to be called last from `START_TEST(force_feedback)` because it can affect other tests).
- Bridges simulated HID device behavior with WinRT force-feedback API expectations.
- Verifies:
  - motor property semantics (`MasterGain`, `IsEnabled`, `SupportedAxes`)
  - async lifecycle/handler semantics and error propagation
  - effect load/start/stop/unload for all effect families
  - HID byte-level correctness for each effect type and parameter variant

### Risks / Fragility
- Highly brittle byte-for-byte HID payload assertions; small implementation drift can fail tests.
- Timing-sensitive async checks (`WaitForSingleObject(5000)`, `wait_hid_expect(100)`).
- Environment-dependent runtime class registration (`REGDB_E_CLASSNOTREG` skip path).
- Explicit Windows-behavior quirks baked in (e.g., supported axes behavior, X/Y usage regardless of HID declaration).
- `todo_wine` assertions indicate known Wine/Windows divergence and unstable expectations.

### Study Notes
- Good reference for HID PID report mapping from WinRT effect parameters to report payload bytes.
- Pay attention to dual use of report IDs across feature/output channels (e.g., `ID 1` appears in different contexts).
- Error code paths are important: e.g., enable failure and unsupported effect handling are validated via async result status/HRESULT.
- Cleanup ordering matters (release COM objects, close HID file, stop virtual HID device, cleanup registry).
