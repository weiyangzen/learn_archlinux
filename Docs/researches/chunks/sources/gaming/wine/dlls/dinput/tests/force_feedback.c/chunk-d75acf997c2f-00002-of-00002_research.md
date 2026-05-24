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
