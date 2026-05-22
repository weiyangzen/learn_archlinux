# Research: sources/base-system/bluez/obexd/client/transfer.h

## Purpose
Declares transfer abstraction APIs used by client profile modules and session engine.

## Important symbols/config
- Opaque `struct obc_transfer` and callback typedef `transfer_callback_t`.
- Creation APIs: `obc_transfer_get`, `obc_transfer_put`.
- Registration/control APIs:
  - `obc_transfer_register`, `obc_transfer_unregister`, `obc_transfer_set_callback`, `obc_transfer_start`.
- Metadata/accessors:
  - `obc_transfer_get_operation`, `obc_transfer_set_apparam`, `obc_transfer_get_apparam`, `obc_transfer_get_contents`, `obc_transfer_get_path`, `obc_transfer_get_size`.
- D-Bus helper: `obc_transfer_create_dbus_reply`.
- Header injection: `obc_transfer_add_header`.

## Dependencies
- GLib/DBus/GError types in signatures.

## Integration role
Stable interface between profile modules and underlying transfer implementation.

## Risks
- Ownership semantics for app params and custom headers are transferred to transfer object once set/added.

## Study notes
- API supports both protocol-level and convenience operations (e.g., read-back via `obc_transfer_get_contents`).
