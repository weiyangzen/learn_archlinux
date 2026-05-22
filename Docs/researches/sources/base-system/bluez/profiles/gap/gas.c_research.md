# Research: sources/base-system/bluez/profiles/gap/gas.c

## Purpose
Implements BlueZ's LE GAP profile plugin-side handling for a connected remote device. It discovers the remote GAP service (`0x1800`) and reads selected GAP characteristics to populate local device state:
- Device Name
- Appearance
- Peripheral Preferred Connection Parameters (PPCP)

## Important Symbols And Configuration
- `#define GAP_UUID16 0x1800`: UUID used to locate Generic Access service in the remote GATT DB.
- `struct gas`: per-service runtime context (`device`, `db`, `client`, discovered GAP service attribute).
- Lifecycle:
  - `gap_probe`: allocates and attaches `struct gas`.
  - `gap_accept`: clones GATT client/db refs, scans GAP service, triggers characteristic reads.
  - `gap_remove` / `gas_free`: cleanup and ref release.
- Characteristic handlers:
  - `handle_device_name` -> `read_device_name_cb`
  - `handle_appearance` -> `read_appearance_cb`
  - `handle_ppcp` -> `read_ppcp_cb`
- Validation and parsing helpers:
  - `name2utf8`: bounded copy, UTF-8 conversion, trims whitespace.
  - `uuid_cmp`: compact UUID16-vs-UUID compare.
- Profile registration object:
  - `gap_profile` (`.name = "gap-profile"`, bearer LE, `remote_uuid = GAP_UUID`)
  - Registered via `gap_init`, unregistered via `gap_exit`, exported with `BLUETOOTH_PLUGIN_DEFINE`.

## Dependencies
- BlueZ shared/core headers and APIs:
  - GATT/ATT: `gatt-db`, `gatt-client`, `att`
  - Device/service/profile management: `device.h`, `service.h`, `profile.h`, `adapter.h`
  - Bluetooth UUID/HCI helpers
- GLib memory/string utilities (`g_new0`, `g_free`, `g_strdup`, `g_strstrip`).

## Integration Role
- Acts as a narrow GAP data synchronizer after LE service accept.
- Uses asynchronous GATT reads to pull remote identity/connection preference metadata and writes results into BlueZ device state:
  - `btd_device_device_set_name`
  - `device_set_appearance`
  - `btd_device_set_conn_param`
- Signals service connection/disconnection completion through:
  - `btd_service_connecting_complete`
  - `btd_service_disconnecting_complete`

## Risks And Edge Cases
- Only one GAP service is expected; additional GAP services log an error and are ignored.
- Unsupported GAP characteristics are ignored (explicit TODO for peripheral privacy).
- PPCP persistence is guarded by strict validity checks; malformed/out-of-range values are discarded.
- If GAP attribute discovery fails, accept completes with error and runtime refs are reset.
- `handle_appearance` is gated by `device_get_appearance(...)`; verify semantics when tracing why appearance reads may be skipped in some states.

## Study Notes
- Core flow: `probe -> accept -> foreach GAP char -> async read callbacks -> device state updates`.
- Good reference point for BlueZ plugin lifecycle, object ownership (ref/unref), and defensive handling of remote GATT data.
