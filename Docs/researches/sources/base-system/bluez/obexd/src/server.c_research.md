# Research: sources/base-system/bluez/obexd/src/server.c

## Purpose
Creates and manages OBEX server instances by combining registered service drivers with transport drivers.

## Important symbols/config
- Global server list `servers`.
- `init_server(service, transports)` starts compatible transports for a service bitmask.
- `obex_server_init()` checks service and transport availability, then instantiates combinations.
- `obex_server_new_connection()` delegates to `obex_session_start()`.
- `obex_server_exit()` stops transports and frees per-server service lists.

## Dependencies
- Service registry (`service.c`) and transport registry (`transport.c`).
- Session engine (`obex.c`).

## Integration role
Topology builder connecting control-plane plugin registrations to runtime listening endpoints.

## Risks
- Startup skips failing transport/service combinations silently except debug logs.
- Multiplicative service x transport instantiation can grow quickly if many plugins register.

## Study notes
- Service list returned for specific mask is copied and later freed per server instance.
