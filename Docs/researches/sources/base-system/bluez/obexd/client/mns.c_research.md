# Research: sources/base-system/bluez/obexd/client/mns.c

## Purpose
Implements Message Notification Server (MNS) OBEX plugin endpoint that receives MAP event reports and dispatches them to registered MAP client handlers.

## Important symbols/config
- Plugin/session state: `struct mns_session` with event buffer, inbound app params, remote address, MAS instance ID.
- Service registration:
  - `obex_service_driver mns` for `OBEX_MNS` target.
  - MIME driver `mime_event_report` for `x-bt/MAP-event-report` stream handling.
- Request flow:
  - `mns_put()` initializes app params and put stream.
  - `event_report_open/write/close()` capture XML payload, parse attributes with `event_report_parser`, then call `map_dispatch_event()`.
- Event field parsing functions map XML attributes to `struct map_event`.
- Plugin lifecycle via `OBEX_PLUGIN_DEFINE(mns, mns_init, mns_exit)`.

## Dependencies
- obexd plugin/service/mimetype APIs.
- `map-event` dispatch layer.
- Gobex app-param decoder for MAS instance extraction (`MAP_AP_MASINSTANCEID`).

## Integration role
Server-side complement to `map.c` client: receives remote notification pushes and routes them by `(mas_id, remote_address)`.

## Risks
- Event XML parsing is attribute-driven and permissive; unknown attrs ignored.
- Address-based routing assumes stable remote identity string from `obex_getpeername`.

## Study notes
- `manager_register_session`/`manager_unregister_session` are invoked for visibility in obexd session manager.
