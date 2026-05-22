# Research: sources/base-system/bluez/obexd/plugins/syncevolution.c

## Purpose
Implements SyncML OBEX service adapter that proxies data exchange to SyncEvolution over D-Bus.

## Important symbols/config
- Service identity: custom UUID, channel `19`, SyncML target bytes.
- `struct synce_context`: OBEX session + D-Bus connection/object path/watches + response buffer.
- D-Bus interactions:
  - Connect phase calls `org.syncevolution.Server.Connect`.
  - Payload phase calls `org.syncevolution.Connection.Process`.
  - Close phase calls `...Connection.Close`.
  - Signal watches for `Reply` and `Abort` on connection object.
- MIME driver uses custom read/write that shuttle bytes through D-Bus methods and async callbacks.

## Dependencies
- DBus/gdbus, manager D-Bus connection utilities, shared `string_read`.

## Integration role
- Registers OBEX service `OBEX_SYNCEVOLUTION` and corresponding target MIME driver, enabling SyncML handling through external SyncEvolution daemon.

## Risks
- Strong runtime dependency on SyncEvolution service availability and D-Bus API compatibility.
- Error mapping is broad (`-EPERM`/`-EFAULT`) and may obscure root causes.
- Context lifetime spans async callbacks and signal watches; cleanup ordering is important.

## Study notes
- This is a protocol bridge, not a local sync implementation.
