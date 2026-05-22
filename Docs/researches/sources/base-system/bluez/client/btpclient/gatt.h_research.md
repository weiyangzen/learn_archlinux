# Research: sources/base-system/bluez/client/btpclient/gatt.h

## Purpose
Declares GATT BTP service lifecycle API.

## Important symbols/config
- `gatt_register_service(struct btp *btp_, struct l_dbus *dbus_, struct l_dbus_client *client)`
- `gatt_unregister_service(struct btp *btp)`
- `gatt_is_service_registered(void)`

## Dependencies
- Type dependencies are provided by including translation units.
- Called by CORE service (`core.c`).

## Integration role
Exposes module attach/detach controls for command routing through BTP.

## Risks
- Minimal API surface provides only boolean/void outcomes; no reason-coded failures.

## Study notes
Follows the same lifecycle pattern as GAP and BAP, reinforcing the modular BTP service design.
