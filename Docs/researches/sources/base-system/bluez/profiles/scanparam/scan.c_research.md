# Research: `sources/base-system/bluez/profiles/scanparam/scan.c`

## Purpose
Implements the BlueZ Scan Parameters Client profile plugin on the daemon side. It discovers Scan Parameters Service characteristics on a remote LE device, writes scan interval/window defaults, and subscribes to Scan Refresh notifications to re-send parameters when requested.

## Important Symbols And Config
- `struct scan`: per-service runtime state (`btd_device`, `gatt_db`, `bt_gatt_client`, discovered service attribute, interval/window handle, notification callback id).
- UUID constants:
  - `SCAN_INTERVAL_WIN_UUID (0x2A4F)` for Scan Interval Window characteristic.
  - `SCAN_REFRESH_UUID (0x2A31)` for Scan Refresh characteristic.
- `SERVER_REQUIRES_REFRESH (0x00)`: only refresh trigger value handled.
- `write_scan_params(...)`: writes 4-byte payload (`interval`,`window`) using `bt_gatt_client_write_without_response`.
- Configuration source: `btd_opts.defaults.le.scan_interval_autoconnect` and `scan_win_autoconnect`; falls back to `0x60`/`0x30` if unset.
- Profile entrypoints:
  - `scan_param_probe`, `scan_param_remove`
  - `scan_param_accept`, `scan_param_disconnect`
- Plugin registration: `BLUETOOTH_PLUGIN_DEFINE(scanparam, ...)` with `scan_profile` (`remote_uuid = SCAN_PARAMETERS_UUID`, LE bearer).

## Dependencies
- BlueZ core/service framework: `src/profile.h`, `src/service.h`, `src/device.h`, `src/btd.h`.
- ATT/GATT shared stack: `src/shared/gatt-db.h`, `src/shared/gatt-client.h`, `src/shared/att.h`.
- UUID/address helpers and logging: `bluetooth/uuid.h`, `bluetooth/bluetooth.h`, `src/log.h`.

## Integration Role
- Activated when remote device exposes `SCAN_PARAMETERS_UUID`.
- On `accept`, clones current GATT client/db refs, finds scan-parameter service, enumerates characteristics, and:
  - writes initial interval/window once interval-window handle is found.
  - enables notifications on scan-refresh characteristic.
- On refresh notify value `0x00`, rewrites scan params.
- Cleans up on disconnect/remove through `scan_reset` and `scan_free`.

## Risks / Edge Cases
- `refresh_value_cb` accesses `value[3]` without explicit `length >= 4` guard.
- `scan_reset`/`scan_free` assume handles/clients are valid enough for unregister/unref paths; generally safe in BlueZ patterns but sensitive to partial initialization.
- Multiple matching scan-parameter services are treated as an error and only first is considered.
- No retry/error propagation for `write_without_response` failures.

## Study Notes
- This is the modern daemon-plugin path using `bt_gatt_client`/`gatt_db` (contrasts with legacy `GAttrib` client in `scpp.c`).
- Key execution path: `scan_param_accept -> gatt_db_foreach_service -> handle_characteristic -> handle_iwin/handle_refresh`.
- Behavior tightly couples remote refresh semantics and local autoconnect scan defaults.
