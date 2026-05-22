# Research: sources/base-system/bluez/client/btpclient/bap.h

## Purpose
Public interface for BAP service registration in the BTP client subsystem.

## Important symbols/config
- `bool bap_register_service(struct btp *btp_, struct l_dbus *dbus_, struct l_dbus_client *client);`
- `void bap_unregister_service(struct btp *btp);`
- `bool bap_is_service_registered(void);`

## Dependencies
- Relies on forward declarations/types from included BlueZ/ELL headers in translation units including this header.
- Used by `core.c` for dynamic service register/unregister dispatch.

## Integration role
Defines the service boundary: CORE orchestrator calls into BAP module via this header only.

## Risks
- Header has no include guards in this snippet context (likely handled by compile unit include order/toolchain); fragile if included multiple times in unusual units.
- API surface is minimal; no explicit error detail channel beyond boolean return.

## Study notes
The API mirrors `gap.h`/`gatt.h` patterns, indicating a uniform pluggable-service model for BTP service modules.
