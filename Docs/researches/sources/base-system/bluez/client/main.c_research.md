# Research: `sources/base-system/bluez/client/main.c`

## Purpose
`main.c` is the primary `bluetoothctl` client entrypoint for BlueZ’s D-Bus-driven interactive shell. It wires controller/device discovery, per-device operations, advertising, GATT interaction, bearer handling (LE/BREDR), and submenu integration into one command surface.

## Important Symbols And Configuration
- Global state:
  - `dbus_conn`: system bus connection used across modules.
  - `ctrl_list`, `default_ctrl`, `default_dev`, `default_attr`, `default_local_attr`: active controller/device/attribute context.
  - `battery_proxies`: tracked `org.bluez.Battery1` proxies.
  - `filter`: discovery filter struct (`transport`, `pattern`, `rssi`, `pathloss`, `uuids`, `duplicate`, `discoverable`, `auto_connect`, `set`, `active`).
- Core lifecycle handlers:
  - `connect_handler`, `disconnect_handler`: shell prompt and state reset on bluetoothd connect/disconnect.
  - `proxy_added`, `proxy_removed`, `property_changed`: object-model synchronization for BlueZ interfaces.
- Device/controller lookup helpers:
  - `find_ctrl*`, `find_proxy_by_address`, `find_proxies_by_iface`, `find_parent`, `proxy_is_child`.
- Command handlers (major groups):
  - Controller: `cmd_list`, `cmd_show`, `cmd_select`, `cmd_power`, `cmd_pairable`, `cmd_discoverable`.
  - Discovery/filter: `cmd_scan`, `cmd_scan_filter_*`, filter clear helpers.
  - Device operations: `cmd_info`, `cmd_pair`, `cmd_connect`, `cmd_disconn`, `cmd_trust`, `cmd_block`, `cmd_remove`.
  - GATT: `cmd_list_attributes`, `cmd_select_attribute`, `cmd_read`, `cmd_write`, `cmd_notify`, register/unregister app/service/chrc/desc.
  - Advertising: `cmd_advertise`, `cmd_advertise_*`, ad clear table.
  - Adv monitor: `cmd_adv_monitor_*`.
  - Bearer-specific LE/BREDR actions: `cmd_connect_le`, `cmd_disconnect_bredr`, etc.
- Menus:
  - `main_menu`, plus submenus `advertise`, `monitor` (adv monitor), `scan`, `gatt`, `le`, `bredr`.
- Program bootstrap/teardown in `main()`:
  - Initializes shell/options, bus client, watches, timeout policy, and dynamically adds/removes extra module submenus (`admin`, `player`, `mgmt`, `assistant`, `hci`, `telephony`).

## Dependencies
- External libs: GLib/GList, libdbus, BlueZ `gdbus` client wrappers.
- Internal shared utilities: `src/shared/{shell,mainloop,timeout,util,ad}.h`.
- Integrated client modules: `agent`, `gatt`, `advertising`, `adv_monitor`, `admin`, `player`, `mgmt`, `assistant`, `hci`, `telephony`, `print`.

## Integration Role
This file is the central orchestrator for the user-facing CLI session. It maps BlueZ D-Bus object changes to CLI state, routes user commands to either direct D-Bus calls or delegated module APIs, and maintains contextual defaults that other modules depend on (selected controller/device/attribute).

## Risks And Observations
- Stateful global design means subtle ordering bugs are possible when proxies disappear mid-operation.
- Filter management (`filter.set`, `filter.active`) is spread across commands; inconsistent transitions could cause stale scan behavior.
- Some commands assume argument presence (e.g., direct `argv[1]` paths) and rely on shell command metadata to enforce usage.
- Mixed `g_free`/`free` usage appears intentional by allocator source, but requires care when extending code.
- Cleanup uses `proxy_leak` print path for remaining proxies; useful for diagnostics but can mask ownership ambiguity during refactors.

## Study Notes
- Start by tracing `proxy_added`/`proxy_removed`/`property_changed` to understand runtime model updates.
- Then map `main_menu` entries to command handlers and to delegated module calls.
- For scan behavior, follow `cmd_scan` -> `set_discovery_filter` -> D-Bus callbacks and auto-connect pattern logic.
- For GATT workflows, track selection state (`default_attr`/`default_local_attr`) before read/write/notify operations.
