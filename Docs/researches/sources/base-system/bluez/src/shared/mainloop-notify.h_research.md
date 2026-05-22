# Research: sources/base-system/bluez/src/shared/mainloop-notify.h

## Purpose
Small declaration header for mainloop notify lifecycle hooks.

## Important symbols/config
- `mainloop_notify_init()`
- `mainloop_notify_exit()`

## Dependencies
- Implemented in `mainloop-notify.c`.

## Integration role
Imported by multiple mainloop backends to centralize systemd/watchdog setup and teardown.

## Risks
- None in header itself; behavior risks live in implementation.

## Study notes
- Intentionally minimal API surface.
