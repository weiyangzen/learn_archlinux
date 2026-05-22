# Research: sources/base-system/bluez/doc/org.bluez.AdvertisementMonitor.rst

## Purpose
Defines per-monitor object API (`org.bluez.AdvertisementMonitor1`) for passive advertisement matching jobs.

## Important symbols/config
- Lifecycle/match callbacks: `Activate`, `Release`, `DeviceFound(device)`, `DeviceLost(device)`.
- Key properties: `Type`, RSSI thresholds/timeouts, `RSSISamplingPeriod`, pattern tuples.
- `Type="or_patterns"` requires `Patterns` with `(start_position, ad_type, content)`.
- Experimental interface.

## Dependencies and relations
- Managed through `AdvertisementMonitorManager1` registration.
- Matching may be active without regular discovery sessions.

## Integration role
Event-driven monitoring abstraction for targeted advertisement tracking.

## Risks and edge cases
- Threshold+timeout tuning errors cause flapping/missed detections.
- Sampling-period behavior partly delegated/unimplemented in user-space path.

## Study notes
- Treat `DeviceFound/Lost` as state transitions; pair with device RSSI/property tracking.
