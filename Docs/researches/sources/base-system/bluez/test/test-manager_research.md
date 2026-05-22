# Research: sources/base-system/bluez/test/test-manager

## Purpose
Monitors adapter add/remove events from BlueZ object manager.

## Important symbols/config
- Signal handlers for `InterfacesAdded`/`InterfacesRemoved`, filtering `org.bluez.Adapter1`.
- Performs initial adapter presence probe via `bluezutils.find_adapter()`.

## Dependencies
- `dbus`, GLib mainloop, local `bluezutils`.

## Integration role
Simple lifecycle watcher for adapter hotplug/service restart scenarios.

## Risks
- Narrow scope (adapter only), no detailed property dump.

## Study notes
Handy lightweight process to leave running during USB/Bluetooth controller plug tests.
