# Research: sources/base-system/bluez/test/example-advertisement

## Purpose
Reference LE advertiser implementation registering a `org.bluez.LEAdvertisement1` object and optional timed shutdown.

## Important Symbols / Config
- `Advertisement` base object supports Service UUIDs, ManufacturerData, ServiceData, LocalName, Includes, custom Data.
- `TestAdvertisement` pre-populates heart-rate/battery UUIDs and sample payloads.
- Uses `LEAdvertisingManager1.RegisterAdvertisement()` and later unregisters.

## Dependencies
- `dbus` stack + GLib mainloop + optional threading for timeout.

## Integration Role
- Demonstrates minimal adapter discovery, powering adapter, and advertisement registration callbacks.

## Risks / Caveats
- `UnregisterAdvertisement(test_advertisement)` passes object instead of path; depends on D-Bus Python coercion behavior.
- No defensive cleanup if registration fails before mainloop exit.

## Study Notes
Good template for composing advertisement property dictionaries and associated D-Bus signatures.
