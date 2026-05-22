# Research: sources/base-system/bluez/doc/bluetoothctl-scan.rst

- Purpose: Scan submenu reference for discovery filter management.
- Important symbols/config: Filters for `uuids`, `rssi`, `pathloss`, `transport`, `duplicate-data`, `discoverable`, `pattern`, `auto-connect`, plus `clear`.
- Dependencies: `org.bluez.Adapter(5)` `SetDiscoveryFilter` and controller capability (LE/BR-EDR support combinations).
- Integration role: Primary tuning interface for discovery selectivity and scan-time behavior.
- Risks: Filter interactions can hide devices unexpectedly; pattern matching behavior is OR-combined across clients and may be ignored if other clients scan unfiltered.
- Study notes: For reproducible discovery tests, explicitly `clear` filters and reapply in a known order.
