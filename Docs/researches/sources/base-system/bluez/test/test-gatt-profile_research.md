# Research: sources/base-system/bluez/test/test-gatt-profile

## Purpose
Registers a minimal `GattProfile1` object inside a local application for profile advertisement/testing.

## Important symbols/config
- `Profile` exposes `UUIDs` property and `Release()` callback.
- `Application` returns managed profile objects through `ObjectManager`.
- CLI option `--uuid` sets advertised UUID (random generated if absent).

## Dependencies
- `dbus`, `dbus.service`, GLib mainloop, `bluezutils`, `uuid`.

## Integration role
Test harness for profile-level registration interactions with `GattManager1`.

## Risks
- Bug: `GetAll` returns `self.get_properties[...]` instead of calling function, likely runtime error.
- Minimal behavior beyond registration.

## Study notes
Highlights profile object model but includes an instructive implementation defect.
