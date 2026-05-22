# adv_monitor.h research

## Purpose
Declares command-side APIs for advertisement monitor manager/app/monitor operations.

## Important symbols and config
- Manager lifecycle: `adv_monitor_add_manager`, `adv_monitor_remove_manager`.
- App lifecycle: `adv_monitor_register_app`, `adv_monitor_unregister_app`.
- RSSI config setters:
  - `adv_monitor_set_rssi_threshold`
  - `adv_monitor_set_rssi_timeout`
  - `adv_monitor_set_rssi_sampling_period`
- Monitor object operations:
  - `adv_monitor_add_monitor`, `adv_monitor_print_monitor`, `adv_monitor_remove_monitor`
- Capability output: `adv_monitor_get_supported_info`.

## Dependencies
- Requires DBus/GDBus types in caller compilation context.

## Integration role
Header boundary between shell command parser and monitor implementation.

## Risks and caveats
- No explicit ownership/lifetime annotations for string/argv parameters.

## Study notes
- API shape mirrors the shell command surface closely.
