# Research: sources/base-system/bluez/obexd/src/server.h

## Purpose
Declares server instance structure and lifecycle APIs.

## Important symbols/config
- `struct obex_server` fields: selected transport driver, transport private data, attached service drivers list.
- APIs: `obex_server_init`, `obex_server_exit`, `obex_server_new_connection`.

## Dependencies
- Transport/service abstractions and GLib list types.

## Integration role
Shared contract between transport listeners and OBEX session startup logic.

## Risks
- Ownership of `drivers` list relies on consistent allocate/free behavior in server init/exit.

## Study notes
- Intentionally compact header; behavioral policy lives in `server.c`.
