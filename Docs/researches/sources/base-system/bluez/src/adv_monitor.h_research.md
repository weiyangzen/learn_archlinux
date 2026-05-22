# Research: sources/base-system/bluez/src/adv_monitor.h

## Purpose
Header contract for advertisement monitor manager creation and event/filter entry points used by discovery pipeline.

## Important symbols/config
- Opaque type: `struct btd_adv_monitor_manager`.
- Lifecycle: `btd_adv_monitor_manager_create/destroy`.
- Capability check: `btd_adv_monitor_offload_enabled`.
- Filtering/notification: `btd_adv_monitor_content_filter`, `btd_adv_monitor_notify_monitors`.
- Device/power cleanup hooks: `btd_adv_monitor_device_remove`, `btd_adv_monitor_power_down`.

## Dependencies
- Depends on `adapter.h`, `src/shared/ad.h`, and queue/device forward declarations.

## Integration role
- Used by adapter/discovery code to route advertisement data through monitor matching and notify monitor apps.

## Risks
- API exposes queue-based ownership semantics (caller frees queue container only) that must be respected.
- Incorrect call order around power-down/device-removal can leak stale monitor device state.

## Study notes
- Confirm all callers free returned queue from `btd_adv_monitor_content_filter` correctly.
