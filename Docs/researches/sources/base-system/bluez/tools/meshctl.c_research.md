# Research: `sources/base-system/bluez/tools/meshctl.c`

## Purpose
Interactive CLI for BlueZ mesh over GATT proxy/provisioning. It manages adapters/devices over BlueZ D-Bus, discovers mesh services, provisions nodes, opens proxy sessions, and exposes operator commands for connect/disconnect/security/network info.

## Important symbols and configuration
- Core state:
  - `struct adapter`, `struct mesh_device`
  - global `connection` context (`device`, `data_in/out`, `session_open`, `unicast`, `net_idx`, `type`).
- Connection type constants: `CONN_TYPE_NETWORK`, `CONN_TYPE_IDENTITY`, `CONN_TYPE_PROVISION`.
- Service/characteristic UUID handling:
  - Provisioning in/out: `2adb`, `2adc`
  - Proxy in/out: `2add`, `2ade`
- Major flows:
  - Discovery/filtering: `cmd_scan_unprovisioned()`, `set_scan_filter_commit()`, `update_device_info()`.
  - Provisioning: `cmd_start_prov()`, `notify_prov_out_cb()`, `mesh_prov_done()`.
  - Proxy session: `cmd_connect()`, `notify_proxy_out_cb()`, `net_session_open()`.

## Dependencies
- GLib + GDBus helper layer (`gdbus/gdbus.h`).
- BlueZ mesh-gatt modules (`mesh-net`, `prov`, `net`, `keys`, `node`, etc.).
- Local JSON persistence via `prov-db` (`prov_db.json`, `local_node.json`).

## Integration role
Legacy/operator-facing mesh control shell that ties together BlueZ D-Bus object tracking with mesh provisioning/proxy protocol logic in `mesh-gatt/*` modules.

## Risks and notable issues
- `find_device_by_proxy()` has a shadowed variable bug and can return incorrect matches.
- `cmd_start_prov()` warns on invalid UUID length but does not abort immediately.
- Extensive global mutable state (`discovering`, `default_ctrl`, `connection`) makes reentrancy and edge-case recovery fragile.
- Manual path formatting with `sprintf` relies on careful length math.

## Study notes
- `proxy_added()/property_changed()` are the best entry points for runtime behavior.
- Follow `mesh_session_setup()` to understand how discovered GATT objects become active mesh data channels.
- Use command handlers in `main_menu` as an operational index.
