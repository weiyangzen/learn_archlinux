# Research: sources/base-system/bluez/profiles/input/device.h

## Purpose
Public header for Classic HID input-device module; defines constants, UHID mode enum, and externally consumed API.

## Important Symbols And Config
- L2CAP PSM constants:
  - `L2CAP_PSM_HIDP_CTRL` (`0x11`)
  - `L2CAP_PSM_HIDP_INTR` (`0x13`)
- `uhid_state_t`: `UHID_DISABLED`, `UHID_ENABLED`, `UHID_PERSIST`.
- Config setters/getters exposed to plugin init path:
  - `input_set_idle_timeout`, `input_set_userspace_hid`, `input_set_classic_bonded_only`, `input_get_classic_bonded_only`.
- Lifecycle/channel APIs:
  - register/unregister/connect/disconnect
  - incoming channel attachment (`input_device_set_channel`, `input_device_close_channels`, `input_device_exists`).

## Dependencies
- Relies on BlueZ types (`struct btd_service`, `bdaddr_t`) and GLib `GIOChannel` via including translation units.

## Integration Role
Shared contract between `manager.c`, `server.c`, and `device.c` for both outbound connections and server-injected inbound channel handling.

## Risks
- API-level coupling is tight; behavioral changes in `device.c` can ripple into server/profile setup.
- `input_set_userspace_hid` string contract is implicit; invalid values only logged at runtime.

## Study Notes
- Treat this header as the minimal control surface for Classic HID profile behavior and security posture.
