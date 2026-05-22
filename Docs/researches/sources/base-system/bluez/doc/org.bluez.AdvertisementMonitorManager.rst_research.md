# Research: sources/base-system/bluez/doc/org.bluez.AdvertisementMonitorManager.rst

## Purpose
Documents manager API (`org.bluez.AdvertisementMonitorManager1`) for registering/unregistering monitor hierarchies.

## Important symbols/config
- Methods: `RegisterMonitor(application)`, `UnregisterMonitor(application)`.
- Capabilities: `SupportedMonitorTypes`, `SupportedFeatures` (e.g., `controller-patterns`).
- Registration identity couples root path + D-Bus connection.
- Experimental interface.

## Dependencies and relations
- Expects children implementing `org.bluez.AdvertisementMonitor1`.
- Used by `bluetoothctl-monitor`.

## Integration role
Entry point for monitor job lifecycle and feature discovery.

## Risks and edge cases
- Failing to unregister leaves stale monitor ownership until disconnect.
- Feature mismatch between app assumptions and controller/daemon support.

## Study notes
- Probe `SupportedMonitorTypes/Features` before exporting monitors.
