# adv_monitor.c research

## Purpose
Implements local advertisement-monitor application support for bt-shell. It can register monitor objects over DBus, manage monitor patterns/RSSI criteria, and print supported manager capabilities.

## Important symbols and config
- Paths/interfaces:
  - App root: `ADV_MONITOR_APP_PATH` (`/org/bluez/adv_monitor_app`)
  - Monitor iface: `org.bluez.AdvertisementMonitor1`
- Core structs:
  - `rssi_setting`, `pattern`, `adv_monitor`
  - `adv_monitor_manager` (`supported_types`, `supported_features`, `proxy`, `app_registered`)
- DBus methods implemented on monitor objects: `Release`, `Activate`, `DeviceFound`, `DeviceLost`.
- Dynamic properties exported: `Type`, optional RSSI fields, optional `Patterns`.
- Public command-side APIs: manager add/remove, app register/unregister, RSSI setters, add/print/remove monitor, supported-info dump.

## Dependencies
- `gdbus/gdbus.h`, `src/shared/ad.h`, `src/shared/util.h`, `src/shared/shell.h`.
- GLib `GSList` for monitor/pattern lists.

## Integration role
Acts as an in-process advertisement monitor app that can be registered to BlueZ’s monitor manager. It is driven by CLI commands and emits per-monitor DBus objects with dynamic properties.

## Risks and caveats
- `adv_monitor_register_app` flips `app_registered = TRUE` immediately after queuing method call, not on successful reply.
- `parse_pattern` uses `atoi` into byte fields without strict range validation.
- `adv_monitor_remove_monitor` uses `g_slist_foreach` while removing entries from same list when deleting all; mutation during iteration is fragile.
- Supported type/feature list stores borrowed `char *` pointers from DBus iteration (no string duplication).

## Study notes
- Pattern argument encoding is 3-tuple repeated: `<start_pos> <ad_data_type> <hex-content>`.
- RSSI settings are lazy-initialized via `get_current_rssi()` and consumed on monitor creation.
- Good example of conditional DBus property exposure through `exists` callbacks.
