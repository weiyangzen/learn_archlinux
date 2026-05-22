# Research: sources/base-system/bluez/attrib/gattrib.h

## Purpose
Declares `GAttrib`, a compatibility wrapper around BlueZ shared `bt_att`/`bt_gatt_client` APIs with GLib-style callbacks and request/notification registration helpers.

## Important symbols/config
- Constants:
  - `GATTRIB_ALL_REQS` (wildcard request opcode registration)
  - `GATTRIB_ALL_HANDLES` (wildcard handle registration)
- Core API:
  - lifecycle: `g_attrib_new/ref/unref`
  - transport access: `g_attrib_get_channel`, `g_attrib_get_att`
  - request send/cancel: `g_attrib_send`, `g_attrib_cancel`, `g_attrib_cancel_all`
  - notify registration: `g_attrib_register/unregister(_all)`
  - buffer/mtu/client: `g_attrib_get_buffer`, `g_attrib_set_mtu`, `g_attrib_attach_client`
  - destroy hook: `g_attrib_set_destroy_function`

## Dependencies
- GLib (`GIOChannel`, callback types) and shared BlueZ ATT/GATT client types (`bt_att`, `bt_gatt_client`).

## Integration role
Serves as the async transport shim that legacy `attrib/` code uses instead of interacting with shared ATT client internals directly.

## Risks
- API allows wide wildcard registrations; careless usage can produce noisy callbacks.
- Caller must coordinate cancellation/unregistration to avoid stale user data callbacks.

## Study notes
Read with `gattrib.c` for concrete callback wiring and request-tracking behavior.
