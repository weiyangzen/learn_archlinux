# Research: sources/base-system/bluez/src/adv_monitor.c

## Purpose
Implements `org.bluez.AdvertisementMonitorManager1` and monitor orchestration between D-Bus apps and kernel mgmt advertisement monitor offload. It validates remote monitor definitions, merges compatible monitor patterns, pushes monitor rules to kernel, and emits found/lost callbacks.

## Important symbols/config
- D-Bus interfaces: `org.bluez.AdvertisementMonitor1`, `org.bluez.AdvertisementMonitorManager1`.
- Core entities: `btd_adv_monitor_manager`, `adv_monitor_app`, `adv_monitor`, `adv_monitor_merged_pattern`, `adv_monitor_device`.
- Parsing/validation: `parse_monitor_type`, `parse_rssi_and_timeout`, `parse_patterns`.
- Merge/state machine: `merge_rssi`, `merged_pattern_add/remove/replace`, `merged_pattern_process_next_step`.
- Kernel mgmt ops/events: add/remove monitor commands and handlers for `MGMT_EV_ADV_MONITOR_REMOVED`, `...DEVICE_FOUND`, `...DEVICE_LOST`.
- Runtime filtering APIs exported to rest of daemon:
  - `btd_adv_monitor_content_filter`
  - `btd_adv_monitor_notify_monitors`
  - `btd_adv_monitor_device_remove`
  - `btd_adv_monitor_power_down`

## Dependencies
- BlueZ shared utilities (`queue`, `timeout`, `util`), mgmt transport (`shared/mgmt`), D-Bus proxy/client APIs (`gdbus`), adapter/device APIs, and global config (`btd_opts.advmon.rssi_sampling_period`).

## Integration role
- Sits between scanned advertisements and app-facing monitor callbacks.
- Uses kernel offload when available but still does userspace content/RSSI filtering and per-device timer tracking for correctness.
- Cooperates with adapter discovery path via `btd_adapter_device_found(..., monitoring=true)`.

## Risks
- Complex merged-pattern state transitions (`ADDING/REMOVING/STABLE`) are sensitive to callback ordering and failure handling.
- Pattern equality is order-sensitive; semantically equivalent pattern sets in different order are treated as distinct.
- Per-device timer and found/lost state can drift under timing jitter or power transitions if not carefully maintained.

## Study notes
- Trace one monitor lifecycle end-to-end: register -> proxy added -> parse -> merged pattern mgmt add -> `Activate()` -> found/lost.
- Review failure branches that call `merged_pattern_destroy_monitors` to understand teardown guarantees.
