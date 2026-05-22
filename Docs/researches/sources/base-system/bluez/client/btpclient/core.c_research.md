# Research: sources/base-system/bluez/client/btpclient/core.c

## Purpose
Implements BTP CORE service command handlers and service lifecycle orchestration for dynamic registration/unregistration of GAP/GATT/BAP services.

## Important symbols/config
- `static struct btp *btp`, `static struct l_dbus *dbus`: CORE-level context.
- `btp_core_read_commands(...)`: reports supported CORE opcodes.
- `btp_core_read_services(...)`: reports currently supported service bitmask (CORE + GAP).
- `btp_core_register(...)`: handles runtime service registration for GAP/GATT/BAP.
- `btp_core_unregister(...)`: handles runtime service unregistration.
- `core_register_service(...)`: binds all CORE handlers via `btp_register`.

## Dependencies
- Service modules: `gap.h`, `gatt.h`, `bap.h`.
- Shared helpers from `btpclient.h` (`add_supported_command`) and BTP transport API.

## Integration role
Acts as control plane for other BTP modules; this is the entry point used by remote tester to enable/disable protocol service handlers at runtime.

## Risks
- `btp_core_read_services` hardcodes supported bits (`CORE`, `GAP`); may under-report services until registered and can drift from actual capabilities.
- Registration path behavior differs: GAP returns early after register callback path, while others send direct ACK; subtle flow divergence to track.

## Study notes
CORE is thin but central: if service availability or registration behavior is wrong, downstream GAP/GATT/BAP commands never become reachable.
