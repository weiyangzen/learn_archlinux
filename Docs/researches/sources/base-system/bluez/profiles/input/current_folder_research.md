# Folder Research: sources/base-system/bluez/profiles/input

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 13
- Recursive files: 13
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/profiles/input/device.c`

- Status: `OK`
- Implements BlueZ Classic HID profile device runtime (`org.bluez.Input1`) for BR/EDR input devices. It manages HIDP control/interrupt channels, SDP-derived HID metadata, UHID bridging, reconnect policy, and cleanup/dis...
- - `struct input_device`: per-service state (service/device refs, I/O channels, watches, reconnect/report timers, UHID handle, HID metadata flags).

### `sources/base-system/bluez/profiles/input/device.h`

- Status: `OK`
- Public header for Classic HID input-device module; defines constants, UHID mode enum, and externally consumed API.
- - L2CAP PSM constants:

### `sources/base-system/bluez/profiles/input/hidp_defs.h`

- Status: `OK`
- Defines HIDP protocol constants used by userspace HIDP parsing/sending logic.
- - Header masks: `HIDP_HEADER_TRANS_MASK`, `HIDP_HEADER_PARAM_MASK`.

### `sources/base-system/bluez/profiles/input/hog-lib.c`

- Status: `OK`
- Core HID-over-GATT (HoG) runtime library for BlueZ LE input devices. It discovers HID GATT structure, manages reports/notifications, bridges to UHID, and coordinates related services (DIS/BAS/Scan Parameters).
- - Primary state types:

### `sources/base-system/bluez/profiles/input/hog-lib.h`

- Status: `OK`
- Public API for the HoG runtime object (`struct bt_hog`) used by the LE input plugin.
- - Constructors:

### `sources/base-system/bluez/profiles/input/hog.c`

- Status: `OK`
- BlueZ plugin entry for LE HID-over-GATT profile (`input-hog`). It binds `btd_profile` hooks to `bt_hog` library instances and applies policy/config.
- - `struct hog_device`: holds `btd_device` and attached `bt_hog` instance.

### `sources/base-system/bluez/profiles/input/input.conf`

- Status: `OK`
- Template configuration for BlueZ input plugins (Classic HID + LE HoG behavior knobs).
- - `[General]` section:

### `sources/base-system/bluez/profiles/input/manager.c`

- Status: `OK`
- Registers Classic HID profile plugin (`input-hid`) and loads `input.conf` settings into `device.c` runtime knobs.
- - `input_profile` (`struct btd_profile`):

### `sources/base-system/bluez/profiles/input/server.c`

- Status: `OK`
- Implements Classic HID listening server for incoming HIDP connections, authorization checks, and channel handoff into `device.c`.
- - `struct input_server`: per-adapter listener state (`ctrl`, `intr`, pending `confirm`).

### `sources/base-system/bluez/profiles/input/server.h`

- Status: `OK`
- Declares adapter-scoped Classic HID server control API.
- - `server_start(const bdaddr_t *src, bool device_cable_pairing)`

### `sources/base-system/bluez/profiles/input/sixaxis.h`

- Status: `OK`
- Provides static identification data for PlayStation controller cable-pairing variants used by input server compatibility logic.
- - `CablePairingType`: unsupported / sixaxis / ds4.

### `sources/base-system/bluez/profiles/input/suspend-none.c`

- Status: `OK`
- No-op fallback implementation of suspend integration hooks for builds/environments without a suspend backend plugin.
- - `suspend_init(suspend_event suspend, resume_event resume)` returns success (`0`) without registering callbacks.

### `sources/base-system/bluez/profiles/input/suspend.h`

- Status: `OK`
- Defines suspend/resume callback interface used by HoG plugin.
- - Typedefs:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
