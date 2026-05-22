# Research: sources/base-system/bluez/mesh/manager.h

## Purpose
Minimal public manager interface for D-Bus registration and scan cancellation.

## Important symbols/config
- `manager_dbus_init(struct l_dbus *)`
- `manager_scan_cancel(struct mesh_node *)`

## Dependencies
- Used by `dbus.c` and node/control paths.

## Integration role
Small outward-facing surface for management subsystem.

## Risks
- Thin API means behavior assumptions are encoded in implementation; call timing matters.

## Study notes
Most logic lives in `manager.c`.
