# Research: sources/base-system/bluez/client/print.h

## Purpose
Public declaration header for shared D-Bus/property print helpers used by BlueZ client submodules.

## Important symbols and configuration
- `print_property(GDBusProxy *proxy, const char *name)`
- `print_property_with_label(GDBusProxy *proxy, const char *name, const char *label)`
- `print_iter(const char *label, const char *name, DBusMessageIter *iter)`
- `print_uuid(const char *label, const char *name, const char *uuid)`

## Dependencies
- Requires `GDBusProxy` and `DBusMessageIter` type visibility at include site.
- Implementations in `sources/base-system/bluez/client/print.c`.

## Integration role
- Shared utility API boundary consumed by transport/player/telephony client components for uniform rendering.

## Risks and edge cases
- Header has no guards/type wrappers here; relies on project include conventions and compiler unit ordering.
- Signature changes would broadly impact dependent modules.

## Study notes
- Use alongside `print.c`; no behavior is defined in-header.
