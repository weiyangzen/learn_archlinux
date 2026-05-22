# Research: sources/base-system/bluez/doc/bluetoothctl-monitor.rst

- Purpose: Advertisement monitor submenu reference for pattern/RSSI-based monitoring.
- Important symbols/config: RSSI thresholds/timeouts/sampling; `add-or-pattern`, `get-pattern`, `remove-pattern`, `get-supported-info`, `print-usage`.
- Dependencies: `org.bluez.AdvertisementMonitor(5)` and `AdvertisementMonitorManager(5)` support in stack/controller.
- Integration role: Enables event-driven observation of advertisements without full client-side filtering loops.
- Risks: Pattern encoding mistakes (offset/type/content) can silently miss targets; aggressive sampling/thresholds can reduce detection reliability.
- Study notes: Keep monitor IDs and active filters documented during test runs to avoid stale monitor confusion.
