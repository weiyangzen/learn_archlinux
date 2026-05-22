# Research: sources/base-system/bluez/client/btpclient/bap.c

## Purpose
Implements the BTP BAP (Basic Audio Profile test service) bridge for `btpclient`. It exposes minimal BAP commands over the BTP socket and maps them to existing BlueZ D-Bus state.

## Important symbols/config
- `static struct btp *btp`: service-global handle used for BTP send/register operations.
- `static bool bap_service_registered`: registration state flag.
- `btp_bap_read_commands(...)`: reports supported BAP opcodes (`READ_SUPPORTED_COMMANDS`, `DISCOVER`).
- `btp_bap_discover(...)`: validates adapter/device and emits `BTP_EV_BAP_DISCOVERY_COMPLETED` if `ServicesResolved` is true.
- `bap_register_service(...)` / `bap_unregister_service(...)` / `bap_is_service_registered(...)`: service lifecycle.

## Dependencies
- BlueZ shared protocol definitions: `src/shared/btp.h`.
- Common repository helpers from `btpclient.c` via `btpclient.h`:
  - `find_adapter_by_index`, `find_device_by_address`, `add_supported_command`.
- ELL D-Bus proxy property APIs (`l_dbus_proxy_get_property`).

## Integration role
Registered dynamically through CORE service (`core.c`) when BTP `CORE_REGISTER` requests `BTP_BAP_SERVICE`. It piggybacks on already-discovered GATT/service data populated by the global proxy handlers in `btpclient.c`.

## Risks
- `btp_bap_discover` dereferences `dev` without null check after `find_device_by_address`; malformed/unknown address could crash.
- Discovery logic assumes BlueZ `ServicesResolved` already happened; no active discovery path here.
- Supported command bitset is manual; drift possible if opcode table grows.

## Study notes
This file is intentionally small and acts as a protocol shim, not full BAP logic. The real behavior is mostly “validate state then emit synthetic completion event”.
