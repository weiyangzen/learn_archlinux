# Research: `sources/base-system/bluez/plugins/sixaxis.c`

## Purpose
Handles USB cable pairing setup for supported game controllers (Sixaxis/DS4 family) by detecting hidraw devices via udev, creating temporary BlueZ devices, requesting user authorization, and programming the controller’s stored central Bluetooth address.

## Important symbols/config
- Pairing report constants:
  - `DS4_FEATURE_REPORT_PAIRING_INFO` (`0x12`)
  - `DS4_FEATURE_REPORT_PAIRING_INFO_SIZE` (`16`)
- `struct authentication_closure`: tracks pending auth context (`adapter`, `device`, hidraw `fd`, sysfs path, pairing type, auth id).
- `pending_auths` hash table: key `sysfs_path` -> pending closure.
- HID transport helpers:
  - `get_device_bdaddr()` / `get_central_bdaddr()` / `set_central_bdaddr()` with type-specific Sixaxis vs DS4 handlers.
- `setup_device()`:
  - reads controller address,
  - creates/updates temporary device metadata,
  - requests `btd_request_authorization_cable_configured`.
- `agent_auth_cb()`: on authorization success writes adapter BDADDR into controller, marks device non-temporary/trusted for cable pairing, and updates input server cable pairing state.

## Dependencies
- Linux hidraw/ioctl (`HIDIOCGFEATURE`, `HIDIOCSFEATURE`) and udev monitor APIs.
- BlueZ adapter/device/agent APIs and input profile helpers (`server_set_cable_pairing`, pairing lookup from `profiles/input/sixaxis.h`).
- GLib main-loop I/O watch and hash table utilities.

## Integration role
- Plugin init creates udev monitor filtered to `hidraw`, installs GIO watch, and initializes pending-auth registry.
- On hidraw add:
  - identifies supported USB controller by VID/PID/name,
  - opens device node and starts authorization-driven setup.
- On hidraw remove:
  - cancels pending authorization flow and removes temporary device.
- On plugin exit:
  - destroys pending auth closures,
  - removes watch and tears down udev resources.

## Risks
- Controller provisioning depends on hidraw feature report availability; kernel/firmware variance can cause silent setup failures.
- DS4 path includes TODO for link-key handling; only central BDADDR is configured, limiting deeper pairing-state migration.
- Authorization cleanup is sensitive; code uses idle-deferred destruction to avoid double-free during callback cancellation, but this path remains concurrency-prone if modified.

## Study notes
- Existing known HID devices that are already connected or trusted are intentionally skipped to avoid reconfiguration on charging-only reconnects.
- Sixaxis devices receive a hardcoded HID SDP record after successful authorization.
- The plugin priority is `BLUETOOTH_PLUGIN_PRIORITY_LOW`, indicating auxiliary/late policy behavior.
