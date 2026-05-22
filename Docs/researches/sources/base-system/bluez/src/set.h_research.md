# Research: sources/base-system/bluez/src/set.h

## Purpose
Declares Device Set interface constants and public set management APIs.

## Important symbols/config
- D-Bus interface string: `BTD_DEVICE_SET_INTERFACE` (`org.bluez.DeviceSet1`).
- APIs:
  - `btd_set_add_device(...)`
  - `btd_set_remove_device(...)`
  - `btd_set_get_path(...)`

## Dependencies
- Uses BlueZ device type and raw key/SIRK values.

## Integration role
Small bridge header allowing other modules to attach/detach devices to set objects.

## Risks
- API assumes caller supplies valid SIRK and optional key semantics (encrypted vs plaintext).

## Study notes
- Returned `btd_device_set*` is opaque; interaction is intentionally through exported functions only.
