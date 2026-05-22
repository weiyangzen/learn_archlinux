# Research: sources/base-system/bluez/test/example-battery-provider

## Purpose
Simulates a battery provider app implementing `org.bluez.BatteryProvider1` devices under `BatteryProviderManager1`.

## Important Symbols / Config
- `Application` exports ObjectManager with `InterfacesAdded/Removed` signals.
- `Battery` object exposes `Percentage`, optional `Source`, and linked `Device` object path.
- Timers add/remove batteries and periodically drain percentage.

## Dependencies
- `dbus`, GLib mainloop/timers.

## Integration Role
- Demonstrates provider registration, late battery creation, property changes, and unregistration flow.

## Risks / Caveats
- Hardcoded device paths (`/org/bluez/hci0/dev_*`) assume adapter naming.
- Uses simplistic timing; race conditions possible around unregister/removal timing.

## Study Notes
Useful for understanding how third-party battery telemetry can be surfaced to BlueZ via provider objects.
