# Research: sources/base-system/bluez/obexd/client/map-event.h

## Purpose
Defines MAP event schema and callback registration API for notification routing.

## Important symbols/config
- `enum map_event_type` covering new/deleted/shifted messages, delivery/sending states, and memory status.
- `struct map_event` fields include handle, folder transitions, message type, timestamp, subject, sender, priority.
- APIs:
  - `map_register_event_handler(...)`
  - `map_unregister_event_handler(...)`
  - `map_dispatch_event(...)`

## Dependencies
- Uses forward-declared `struct obc_session`.
- C `bool` semantics in API contract comments.

## Integration role
Shared contract between MNS server plugin and MAP client driver.

## Risks
- Event field population is parser-dependent; optional strings may be `NULL`.

## Study notes
- `handle` is `uint64_t`, typically parsed from hex MAP handle strings.
