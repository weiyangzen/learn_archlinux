# Research: sources/base-system/bluez/mesh/error.h

## Purpose
Defines internal mesh error enumeration used across daemon logic and D-Bus error translation.

## Important symbols/config
- `enum mesh_error` values: `NONE`, `FAILED`, `NOT_AUTHORIZED`, `NOT_FOUND`, `INVALID_ARGS`, `IN_PROGRESS`, `BUSY`, `ALREADY_EXISTS`, `DOES_NOT_EXIST`, `CANCELED`, `NOT_IMPLEMENTED`.
- Explicit contract note: order must match `error_table[]` in `dbus.c`.

## Dependencies
- Consumed by all modules returning mesh errors over D-Bus.

## Integration role
Single numeric error taxonomy for internal and external API consistency.

## Risks
- Reordering or insertion without dbus table update corrupts client-visible error mapping.

## Study notes
Treat this header and `dbus.c:error_table` as a lockstep pair.
