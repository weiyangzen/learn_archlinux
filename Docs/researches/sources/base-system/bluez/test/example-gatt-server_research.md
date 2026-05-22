# Research: sources/base-system/bluez/test/example-gatt-server

## Purpose
Comprehensive fake GATT server app implementing multiple services, characteristics, and descriptors for API exercise.

## Important Symbols / Config
- Core abstractions: `Application`, `Service`, `Characteristic`, `Descriptor`.
- Services:
  - `HeartRateService` with notify/read/write control behavior.
  - `BatteryService` with draining battery notify/read characteristic.
  - `TestService` containing plain/encrypted/secure characteristics and writable CUD descriptors.
- Registers through `GattManager1.RegisterApplication()`.

## Dependencies
- `dbus`, GLib timers, Python `array`, random heart-rate generation.

## Integration Role
- Canonical BlueZ Python test for GATT server object model and permission flags (`encrypt-*`, `secure-*`, `writable-auxiliaries`).

## Risks / Caveats
- Test-grade data and periodic timers; not optimized for scale.
- Broadly trusts caller options in write paths.

## Study Notes
Primary reference for implementing custom GATT trees and descriptor relationships in BlueZ D-Bus.
