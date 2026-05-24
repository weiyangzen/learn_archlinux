# Research: sources/gaming/wine/dlls/bluetoothapis/tests/resource.rc

Source group: `group-018501-17e24f4fdec1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/bluetoothapis/tests/Makefile.in`
- **Purpose**: Builds Wine test DLL for `bluetoothapis.dll`.
- **Important symbols/configuration**:
  - `TESTDLL = bluetoothapis.dll`
  - `IMPORTS = bluetoothapis setupapi user32`
  - `SOURCES = device.c gatt.c radio.c resource.rc sdp.c`
- **Dependencies**:
  - Runtime/link dependencies on Bluetooth API DLL, SetupAPI, and User32.
- **Integration role**:
  - Aggregates all Bluetooth API test modules into one test target.
- **Risks**:
  - If imports or source list drift from implementation (new tests added but not listed), coverage silently drops.
- **Study notes**:
  - `resource.rc` inclusion indicates interactive/UI-backed tests are intentionally part of this suite.

## `sources/gaming/wine/dlls/bluetoothapis/tests/device.c`
- **Purpose**: Validates classic Bluetooth device APIs: discovery, enumeration iteration, auth registration/response, remove-device, and optional `BluetoothAuthenticateDeviceEx`.
- **Important symbols/configuration**:
  - Shared helper import: `extern test_for_all_radios(...)` from `radio.c`.
  - Dynamic proc lookup: `pBluetoothAuthenticateDeviceEx` from `bthprops.cpl`.
  - Interactive gates: `winetest_interactive`, message box approval flow, device-selection dialog (`IDD_DEVICESDLG`).
  - Event synchronization: `auth_events[2]`, `device_selected_event`.
- **Dependencies**:
  - Win32 APIs (`user32`, time formatting, dialogs, events), `bluetoothapis.h`, `bthsdpdef.h`, Wine test macros/context helpers.
- **Integration role**:
  - Exercises per-radio behavior and cross-checks returned structures (`BluetoothFind*` + `BluetoothGetDeviceInfo`) under realistic device states.
  - Bridges to UI resources (`resource.h/.rc`) for manual device selection.
- **Risks**:
  - High hardware/environment sensitivity (requires radios/devices, pairing flows, user interaction).
  - Potential flakiness/timeouts (`WaitForMultipleObjects(...,60000)`).
  - Permission/state side effects: enables discovery/incoming connections and may remove remembered devices.
  - Minor assertion quality issue: duplicated `fAuthenticated` equality check (likely intended another field) reduces signal.
- **Study notes**:
  - Good reference for expected error-code contracts (`ERROR_INVALID_PARAMETER`, `ERROR_NO_MORE_ITEMS`, `ERROR_NOT_READY`, etc.).
  - `todo_wine_if(...)` highlights known Windows/Wine behavioral mismatches.

## `sources/gaming/wine/dlls/bluetoothapis/tests/gatt.c`
- **Purpose**: Tests Bluetooth LE GATT enumeration and value-read APIs (`BluetoothGATTGetServices`, `...GetCharacteristics`, `...GetCharacteristicValue`).
- **Important symbols/configuration**:
  - UUID helpers: `le_to_uuid`, `debugstr_BTH_LE_UUID`.
  - LE device enumeration: `test_for_all_le_devices()` via `SetupDi*` + `GUID_BLUETOOTHLE_DEVICE_INTERFACE`.
  - Service interface resolution: `get_gatt_service_iface()` matches device address + `DEVPKEY_Bluetooth_ServiceGUID`.
  - Read-path comparisons: force read from device vs cache flags.
- **Dependencies**:
  - SetupAPI/device property stack (`setupapi.h`, `devpkey.h`, `ddk/bthguid.h`), BLE headers (`bthledef.h`, `bluetoothleapis.h`), Win32 file handles.
- **Integration role**:
  - Connects SetupAPI-discovered device interfaces to GATT API handles, validating both API surface correctness and data consistency across access paths.
- **Risks**:
  - Requires real BLE peripherals/services; absent hardware leads to skips.
  - Windows-version/driver quirks acknowledged (`broken(ERROR_GEN_FAILURE)` path).
  - Share/access mode assumptions in `CreateFileW` may fail on stricter stacks.
- **Study notes**:
  - Strong pattern for probing API contracts: null/invalid handle checks first, then size-query (`ERROR_MORE_DATA`) then retrieval.
  - Useful template for testing cache/device coherence.

## `sources/gaming/wine/dlls/bluetoothapis/tests/radio.c`
- **Purpose**: Covers Bluetooth radio-level API behavior: radio enumeration, close semantics, radio info, connectable/discoverable state, enabling incoming/discovery.
- **Important symbols/configuration**:
  - Core helper: `test_for_all_radios(...)` (reused by other files).
  - Validation of `dwSize` contract and expected errors (`ERROR_REVISION_MISMATCH`, `ERROR_INVALID_HANDLE`, `ERROR_NO_MORE_ITEMS`).
- **Dependencies**:
  - `bluetoothapis.h`, basic Win32 handle/error APIs, Wine test framework.
- **Integration role**:
  - Foundational enumeration harness used directly and by `device.c` for per-radio tests.
  - Verifies global/null-radio behavior (`BluetoothIsConnectable(NULL)`, `BluetoothIsDiscoverable(NULL)`) against per-radio aggregate.
- **Risks**:
  - State-mutating tests (toggle connectability/discovery) may interfere with host environment and ordering-sensitive behavior.
  - Assumes discovery requires incoming connections; stack-specific deviations could fail tests.
- **Study notes**:
  - `test_for_all_radios` is central shared infrastructure; understanding its context push/pop and close behavior is key for reading device tests.

## `sources/gaming/wine/dlls/bluetoothapis/tests/resource.h`
- **Purpose**: Defines IDs for device-selection dialog used by interactive auth tests.
- **Important symbols/configuration**:
  - `IDD_DEVICESDLG 101`
  - `IDC_CBO_DEVICES 102`
  - `IDC_STATIC -1`
- **Dependencies**:
  - Included by `resource.rc` and `device.c` dialog logic.
- **Integration role**:
  - Contract between resource script and runtime dialog procedure (`dialog_proc`).
- **Risks**:
  - ID mismatches would break interactive selection flow silently at runtime.
- **Study notes**:
  - Minimal but critical glue for `DialogBoxA` + `GetDlgItem` path.

## `sources/gaming/wine/dlls/bluetoothapis/tests/resource.rc`
- **Purpose**: Declares modal “Select Device” dialog used to choose target device in interactive authentication tests.
- **Important symbols/configuration**:
  - `IDD_DEVICESDLG` with `IDC_CBO_DEVICES` combo box and Cancel button.
  - Classic dialog style flags and `"MS Shell Dlg"` font.
- **Dependencies**:
  - `resource.h`, Win32 resource headers.
- **Integration role**:
  - UI surface consumed by `device.c::dialog_proc` to populate device list and signal selection event.
- **Risks**:
  - UI-only path; headless/automated runs cannot exercise this branch unless interactive mode is enabled.
- **Study notes**:
  - Combo uses `CBS_DROPDOWN | CBS_HASSTRINGS`; test logic relies on selection-change notification (`CBN_SELCHANGE`).

## `sources/gaming/wine/dlls/bluetoothapis/tests/sdp.c`
- **Purpose**: Validates SDP parsing/enumeration helpers in `bluetoothapis.dll` using crafted byte streams and a sample SDP record.
- **Important symbols/configuration**:
  - Parsing helpers: `test_BluetoothSdpGetElementData*`, `sdp_type_size`, `debugstr_SDP_ELEMENT_DATA`.
  - Container iteration: `BluetoothSdpGetContainerElementData` with `HBLUETOOTH_CONTAINER_ELEMENT`.
  - Attribute traversal/lookup cross-check:
    - `BluetoothSdpEnumAttributes` callback decodes each attribute stream.
    - `BluetoothSdpGetAttributeValue` used for per-attribute verification.
  - Static fixture: `sdp_record_bytes[]` and expected attribute tables.
- **Dependencies**:
  - `bthsdpdef.h`, `bluetoothapis.h`, Wine test assertions/debug output.
- **Integration role**:
  - Pure parser-level coverage independent of hardware; complements radio/device/GATT integration tests.
- **Risks**:
  - Endianness/struct-layout assumptions in handcrafted expectations; fragile if API semantics differ subtly.
  - Memcmp-based struct comparisons can be sensitive to padding if not fully initialized (mostly controlled here).
- **Study notes**:
  - Good canonical examples of SDP type descriptors (int/uint/string/sequence forms) and expected wire encodings.
  - Strong regression value because it checks both iterator and direct-lookup APIs against identical expected outputs.

