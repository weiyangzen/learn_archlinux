# Research: sources/base-system/bluez/profiles/audio/micp.c

## Purpose
Implements BlueZ plugin/profile support for MICP (Microphone Control Profile, MICS UUID). Manages per-device `bt_micp` objects, attach/detach events, and service-level probe/accept flow.

## Important Symbols / Config
- UUID constant: `MICS_UUID_STR` (`0000184D-0000-1000-8000-00805f9b34fb`).
- Per-session struct `micp_data` (`device`, `service`, `micp`, `ready_id`), stored in global `sessions` queue.
- Profile callbacks in `micp_profile`:
  - device: `micp_probe`, `micp_remove`
  - connection: `micp_accept`, `micp_connect`, `micp_disconnect`
  - adapter: `micp_server_probe`, `micp_server_remove`
- Plugin lifecycle:
  - `micp_init()` requires `G_DBUS_FLAG_ENABLE_EXPERIMENTAL`, registers profile + `bt_micp_register` attach hooks.
  - `micp_exit()` unregisters profile and global MICP handler.

## Dependencies
- LE/GATT layers: `src/shared/micp.h`, `src/shared/att.h`, `src/gatt-database.h`, `btd_device_get_gatt_client`, `btd_adapter_get_database`.
- BlueZ profile/service infra: `src/profile.h`, `src/service.h`, adapter/device helpers.
- Queue utility for session tracking.

## Integration Role
- Bridges service discovery/probe to shared `bt_micp` state machine.
- Adds MICP server-side DB via `bt_micp_add_db()` during adapter probe.
- Completes service connection quickly on accept after attach (`btd_service_connecting_complete(service, 0)`).

## Risks / Edge Cases
- Global `sessions` queue must stay coherent across attach/detach and service probe/remove; duplicate probing is guarded and logged as error.
- `micp_connect` / `micp_disconnect` currently return success/no-op behavior, so actual operational semantics depend heavily on shared `bt_micp` internals.
- Experimental-flag dependency means behavior is silently unavailable in default non-experimental deployments.

## Study Notes
- Trace lifecycle in this order: plugin init -> `micp_probe` -> `micp_accept` -> detached callback -> removal.
- Session matching is pointer-based (`bt_micp *`), useful when debugging attach races.
