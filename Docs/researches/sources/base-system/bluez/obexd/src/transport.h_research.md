# Research: sources/base-system/bluez/obexd/src/transport.h

## Purpose
Declares transport driver interface used by server/session layers.

## Important symbols/config
- `struct obex_transport_driver` fields:
- Identity/filtering: `name`, `service` mask compatibility.
- Lifecycle callbacks: `start(server, err)`, `stop(data)`.
- Address helpers: `getpeername`, `getsockname`.
- Registry APIs: register/unregister/list.

## Dependencies
- `struct obex_server`, GLib `GIOChannel` types.

## Integration role
Allows transport plugins to present a common start/stop and address API to OBEX core.

## Risks
- Incomplete callback implementations reduce observability (`peer/sock` names unavailable).

## Study notes
- Transport `service` mask enables selective binding per profile family.
