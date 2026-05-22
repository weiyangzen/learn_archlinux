# Research: sources/base-system/bluez/obexd/client/map-event.c

## Purpose
Implements in-process registry/dispatch for MAP notification handlers keyed by `(device, mas_id)`.

## Important symbols/config
- Handler registry: `static GSList *handlers` of `struct mns_handler`.
- APIs:
  - `map_register_event_handler(session, mas_id, cb, user_data)`
  - `map_unregister_event_handler(session, mas_id)`
  - `map_dispatch_event(mas_id, device, event)`
- Lookup function `find_handler()` compares MAS ID and session destination device.

## Dependencies
- `obc_session_get_destination()` from session layer.
- `map_event` definitions from header.

## Integration role
Bridges MNS plugin (`mns.c`) incoming events and MAP client module (`map.c`) consumer callbacks.

## Risks
- Single handler per `(device, mas_id)`; duplicate registration returns `FALSE`.
- No explicit synchronization primitives.

## Study notes
- Dispatch is best-effort: missing handler drops event silently.
