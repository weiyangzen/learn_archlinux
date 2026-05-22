# Research: sources/base-system/bluez/obexd/client/transport.h

## Purpose
Defines transport abstraction interface for OBEX client connection backends.

## Important symbols/config
- Callback type: `obc_transport_func(GIOChannel *io, GError *err, gpointer user_data)`.
- `struct obc_transport` function table:
  - `connect(source,destination,service,port,func,user_data)`
  - `getpacketopt(io, tx_mtu, rx_mtu)`
  - `disconnect(id)`
  - `getattribute(id, attribute_id)`
- Registry APIs:
  - `obc_transport_register`, `obc_transport_unregister`, `obc_transport_find`.

## Dependencies
- GLib I/O and error types.

## Integration role
Contract between session engine and transport implementations (Bluetooth transport in this group).

## Risks
- `getattribute` returns raw pointer to backend-owned data; caller must treat as transient.

## Study notes
- `connect` returns opaque numeric connection/session id used for disconnect and attribute queries.
