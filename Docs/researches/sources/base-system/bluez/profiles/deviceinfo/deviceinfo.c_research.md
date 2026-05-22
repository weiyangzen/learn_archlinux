# Research: sources/base-system/bluez/profiles/deviceinfo/deviceinfo.c

## Purpose
This file implements the BlueZ `deviceinfo` plugin profile for LE Device Information Service (DIS, UUID `0x180A`). Its active function is to locate the PNP ID characteristic and read it when the service is accepted, then persist the parsed values onto the `btd_device` object.

## Important Symbols And Config
- `PNP_ID_SIZE` (`7`): minimum payload length for PNP ID.
- `read_pnpid_cb(...)`: validates ATT read success and length, then decodes and stores fields via `btd_device_set_pnpid(...)`.
- `handle_pnpid(...)`: issues async read using `bt_gatt_client_read_value(...)`.
- `handle_characteristic(...)`: inspects characteristic UUID and only handles `PNPID_UUID`.
- `foreach_deviceinfo_service(...)`: iterates all chars in matched DIS service(s).
- `deviceinfo_accept(...)`: profile entry point; finds DIS services from GATT DB and triggers characteristic handling.
- `deviceinfo_profile`: `btd_profile` descriptor (`BTD_PROFILE_BEARER_LE`, remote UUID `DEVICE_INFORMATION_UUID`).
- `BLUETOOTH_PLUGIN_DEFINE(...)`: registers plugin init/exit hooks.

## Dependencies
- BlueZ core/profile stack: `src/plugin.h`, `src/profile.h`, `src/service.h`, `src/device.h`, `src/adapter.h`.
- GATT discovery/read path: `src/shared/gatt-db.h`, `src/shared/gatt-client.h`.
- Bluetooth UUID helpers: `bluetooth/uuid.h`, `bluetooth/sdp.h`.
- ATT helpers/logging: `attrib/att.h` (`att_ecode2str`), `src/shared/util.h` (`get_le16`), `src/log.h`.

## Integration Role
- Acts as a lightweight consumer of remote DIS data during service accept.
- Bridges remote GATT metadata into local device identity state (`source`, `vendor`, `product`, `version`) used elsewhere in BlueZ for device classification/policy.
- Uses no long-lived per-device state in this module; lifecycle is driven by profile callbacks.

## Risks And Edge Cases
- Only PNP ID is parsed; other DIS characteristics are explicitly ignored (debug log only).
- No retry/backoff if read submission fails or ATT read fails.
- Length check is minimum-only (`< 7`), so extra bytes are ignored silently.
- `deviceinfo_probe`/`deviceinfo_remove` are no-ops, so there is no explicit module-side cleanup/state management.

## Study Notes
- This is the newer `bt_gatt_client` + `gatt_db` style integration.
- Compare with `dis.c`, which implements a richer/older `GAttrib` request-queue based DIS client abstraction with notification callback support.
