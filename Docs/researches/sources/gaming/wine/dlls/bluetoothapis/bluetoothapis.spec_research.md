# Research: sources/gaming/wine/dlls/bluetoothapis/bluetoothapis.spec

Source group: `group-018500-3c8063c179c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/bluetoothapis/Makefile.in`
- **Purpose**: Build definition for Wine’s `bluetoothapis.dll` module.
- **Important symbols/configuration**:
  - `MODULE = bluetoothapis.dll`, `IMPORTLIB = bluetoothapis`.
  - `IMPORTS = setupapi cfgmgr32 user32` indicates runtime linkage to device-enumeration/config-manager/UI APIs.
  - `EXTRADLLFLAGS = -Wb,--prefer-native` biases toward native implementation when available.
  - `SOURCES`: `bluetoothapis.rc`, `gatt.c`, `main.c`, `sdp.c`.
- **Dependencies**: Wine build system + imported Windows-compatible DLL layers.
- **Integration role**: Ties exported API surface (`.spec`) to concrete implementation units and resources.
- **Risks**: `--prefer-native` may hide Wine behavior differences during testing; missing import updates can break link/runtime.
- **Study notes**: Use this file to map feature areas quickly: radio/auth/device in `main.c`, LE GATT in `gatt.c`, SDP parsing in `sdp.c`.

### `sources/gaming/wine/dlls/bluetoothapis/bluetoothapis.rc`
- **Purpose**: Resource strings for authentication/pairing wizard UI prompts.
- **Important symbols/configuration**:
  - String IDs for title and named/unnamed pairing messages with formatted placeholders (`%1!s!`, `%2!lu!`).
  - `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`.
- **Dependencies**: `resource.h` ID mapping; used by `LoadStringW`/`FormatMessageW`/`MessageBoxW` in auth flow.
- **Integration role**: User-facing fallback path when no auth callback is registered.
- **Risks**: English-only resources; format mismatch bugs would affect pairing prompts.
- **Study notes**: Verify placeholder order/types against `bluetooth_auth_wizard_ask_response()` arguments.

### `sources/gaming/wine/dlls/bluetoothapis/bluetoothapis.spec`
- **Purpose**: Export table and calling conventions for `bluetoothapis.dll`.
- **Important symbols/configuration**:
  - Mix of implemented `stdcall` exports (radio/device discovery, auth, some GATT/SDP) and many `stub` entries.
  - `DllCanUnloadNow` exported as `-private`.
- **Dependencies**: Must align with implementation signatures in C files and Windows ABI expectations.
- **Integration role**: Contract layer for applications loading `bluetoothapis.dll`.
- **Risks**: Stubbed APIs can cause runtime feature gaps; signature mismatches break compatibility/crash.
- **Study notes**: Use as authoritative implementation coverage checklist; compare stubs vs implemented functions in `main.c/gatt.c/sdp.c`.

### `sources/gaming/wine/dlls/bluetoothapis/gatt.c`
- **Purpose**: BLE GATT read/query APIs backed by WineBth IOCTLs.
- **Important symbols/configuration**:
  - Implemented: `BluetoothGATTGetServices`, `BluetoothGATTGetCharacteristics`, `BluetoothGATTGetCharacteristicValue`.
  - Helpers: `debugstr_BTH_LE_UUID`, `debugstr_BTH_LE_GATT_SERVICE`.
  - IOCTLs: `IOCTL_WINEBTH_LE_DEVICE_GET_GATT_SERVICES`, `...GET_GATT_CHARACTERISTICS`, `...READ_CHARACTERISITIC_VALUE`.
  - Flag handling includes cache/device preference; unsupported flags logged via `FIXME`.
- **Dependencies**: `wine/winebth.h`, `bthledef.h`, `bluetoothleapis.h`, Win32 `DeviceIoControl` + overlapped I/O.
- **Integration role**: LE-specific data path used by higher-level Bluetooth clients needing service/characteristic discovery and value read.
- **Risks**:
  - Partial flag semantics (`FIXME` for combined force flags).
  - Size/actual-length behavior is strict; caller buffer mistakes return `ERROR_INVALID_USER_BUFFER`/`ERROR_MORE_DATA`.
  - Typoed struct/IOCTL names (`characterisitic`) reflect backend contract fragility.
- **Study notes**: Track two-phase buffer sizing pattern (`actual` out-param + optional `ERROR_MORE_DATA`) across APIs for caller compatibility.

### `sources/gaming/wine/dlls/bluetoothapis/main.c`
- **Purpose**: Core classic Bluetooth APIs: radio/device enumeration, local radio flags, auth registration/response, pairing initiation, device removal.
- **Important symbols/configuration**:
  - Discovery/enumeration: `BluetoothFindFirst/Next/CloseRadio`, `BluetoothFindFirst/Next/CloseDevice`, `BluetoothGetRadioInfo`, `BluetoothGetDeviceInfo`.
  - Radio mode control: `BluetoothIsConnectable`, `BluetoothEnableIncomingConnections`, `BluetoothIsDiscoverable`, `BluetoothEnableDiscovery`.
  - Authentication pipeline:
    - Listener structs and SRWLOCK-protected lists.
    - `BluetoothRegisterForAuthenticationEx` / `BluetoothUnregisterAuthentication`.
    - CM notifications via `CM_Register_Notification` on `WINEBTH_AUTH_DEVICE_PATH`.
    - Fallback wizard flow (`MessageBoxW`) with resource strings.
    - `BluetoothSendAuthenticationResponseEx`, `BluetoothAuthenticateDeviceEx`.
  - Other: `BluetoothRemoveDevice`, `DllMain`.
- **Dependencies**:
  - SetupAPI/CfgMgr32 for device interface enumeration and notifications.
  - `wine/winebth.h` IOCTL contract (`IOCTL_WINEBTH_*`, `IOCTL_BTH_*`).
  - `user32` for interactive wizard.
- **Integration role**: Main bridge between Win32 Bluetooth API expectations and WineBth driver/device layer.
- **Risks**:
  - Multiple `FIXME("semi-stub!")` indicate incomplete behavior (timestamps, global inquiry over all radios, etc.).
  - Authentication flow uses global listener state; lifecycle/race correctness depends on lock discipline.
  - Some APIs iterate all radios when passed `NULL`; semantics may differ from native edge cases.
  - User-interactive fallback (`MessageBoxW`) can block/headless-break automation scenarios.
- **Study notes**: Focus on lock-protected auth lists and registration/unregistration transitions; this is the most stateful and regression-prone area.

### `sources/gaming/wine/dlls/bluetoothapis/resource.h`
- **Purpose**: Resource ID definitions for auth wizard strings.
- **Important symbols/configuration**:
  - `IDS_AUTH_WIZARD_PAIR_REQUEST_TITLE` = 1
  - `IDS_AUTH_WIZARD_NAMED_PAIR_REQUEST` = 2
  - `IDS_AUTH_WIZARD_UNNAMED_PAIR_REQUEST` = 3
- **Dependencies**: Included by `.rc` and `main.c`.
- **Integration role**: Stable numeric contract between compiled resources and runtime string lookup.
- **Risks**: ID drift between header and RC content would break or misroute UI text.
- **Study notes**: Keep IDs append-only/consistent to preserve translation/resource compatibility.

### `sources/gaming/wine/dlls/bluetoothapis/sdp.c`
- **Purpose**: SDP stream parsing and attribute enumeration utilities.
- **Important symbols/configuration**:
  - Endian read macros: `BTH_READ_UINT16/32/64`, `bth_read_uint128`.
  - Parser helpers: `data_elem_type`, `data_elem_size_desc`, `sdp_elem_read_var_size`, `sdp_read_specific_type`, `sdp_read_element_data`.
  - Public APIs: `BluetoothSdpGetElementData`, `BluetoothSdpGetContainerElementData`, `BluetoothSdpEnumAttributes`, `BluetoothSdpGetAttributeValue`.
  - Type mapping table: `SDP_BASIC_TYPES`.
- **Dependencies**: `bthsdpdef.h` type constants/layouts; Win32 error conventions.
- **Integration role**: Shared parsing layer for RFCOMM/service-discovery consumers expecting Windows SDP API semantics.
- **Risks**:
  - Manual cursor/size arithmetic is sensitive to off-by-one and pointer math errors.
  - Returns/set-last-error behavior varies by function style; caller expectations may be inconsistent.
  - Strict validation rejects malformed streams (good for safety, may expose compatibility differences).
- **Study notes**: Validate container iteration logic carefully (`HBLUETOOTH_CONTAINER_ELEMENT` cursor state) when debugging enumeration issues.

