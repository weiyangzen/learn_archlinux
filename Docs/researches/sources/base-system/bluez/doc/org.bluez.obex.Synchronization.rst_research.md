# File Research: sources/base-system/bluez/doc/org.bluez.obex.Synchronization.rst

## Purpose
Defines `org.bluez.obex.Synchronization1` API for SyncML-style phonebook store location selection and whole-store transfer.

## Important Symbols / Config
- Methods: `SetLocation`, `GetPhonebook`, `PutPhonebook`.
- Location values include internal store and specific SIM indices.
- Transfer-producing methods return transfer object path + initial properties.

## Dependencies
- Requires OBEX sync-capable session target.
- Uses `org.bluez.obex.Transfer1` for progress/outcome.

## Integration Role
Implements coarse-grained synchronization path when full phonebook object exchange is preferred over entry-level PBAP operations.

## Risks
- Whole-store transfers are heavier and can be disruptive on constrained links.
- Location-selection errors are likely across heterogeneous devices.

## Study Notes
- Call `SetLocation` explicitly even when default appears acceptable to make behavior deterministic.
