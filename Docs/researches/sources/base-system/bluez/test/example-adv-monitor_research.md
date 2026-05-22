# Research: sources/base-system/bluez/test/example-adv-monitor

## Purpose
Demonstrates dynamic registration/removal of LE advertisement monitors via `org.bluez.AdvertisementMonitorManager1`.

## Important Symbols / Config
- `AdvMonitor` exposes `org.bluez.AdvertisementMonitor1` properties and callbacks (`Activate`, `Release`, `DeviceFound`, `DeviceLost`).
- `AdvMonitorApp` exports ObjectManager root and emits `InterfacesAdded/Removed` when monitor objects change.
- Sample monitor data exercises valid and invalid monitor configurations intentionally.

## Dependencies
- `dbus`, `dbus.service`, `dbus.mainloop.glib`, `gi.repository.GObject`.
- `threading.Thread` for running test sequence concurrently with mainloop.

## Integration Role
- End-to-end reference for monitor lifecycle: create -> register -> runtime updates -> unregister.
- Reads adapter-supported monitor types/features via Properties API.

## Risks / Caveats
- Busy-wait loops (`while ... is None: pass`) for async replies can burn CPU.
- Uses `raw_input` (Python2 style aliasing assumptions).
- Primarily a manual test harness; no resilience/retry semantics.

## Study Notes
Key file for understanding expected monitor object schema (`Patterns` signature `(yyay)`) and ObjectManager signal behavior.
