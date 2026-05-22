# Research: sources/base-system/bluez/obexd/client/session.c

## Purpose
Core OBEX client session engine: connection setup, D-Bus session object exposure, operation queueing, request processing, owner tracking, and graceful shutdown/error propagation.

## Important symbols/config
- D-Bus interface/path:
  - `SESSION_INTERFACE="org.bluez.obex.Session1"`
  - base path `SESSION_BASEPATH` with monotonic `session%ju` IDs.
- Session model (`struct obc_session`):
  - transport/driver pointers, OBEX handle, queue, current request, owner watch, folder state.
- Pending operation abstraction:
  - `struct pending_request` with function pointer `session_process_t`, optional transfer, callbacks, destroy hooks.
- Connection pipeline:
  - `obc_session_create()` finds/reuses session by tuple and starts connect via transport.
  - `transport_func()` builds `GObex`, adds driver target/features, issues OBEX Connect.
  - `connect_cb()` finalizes callback and error mapping.
- Queue/dispatch:
  - `obc_session_queue()` registers transfer and enqueues.
  - `session_process_queue()` ensures one active op; serial execution.
  - `session_terminate_transfer()` handles completion/cancel/error cleanup.
- Non-transfer operations implemented as queued OBEX ops:
  - `obc_session_setpath`, `obc_session_mkdir`, `obc_session_copy`, `obc_session_move`, `obc_session_delete`, `obc_session_cancel`.
- Session object methods/properties:
  - `GetCapabilities()`; properties Source/Destination/Channel/PSM/Target.

## Dependencies
- Driver and transport registries.
- Transfer subsystem for operation lifecycle and DBus transfer object exposure.
- gobex for protocol operations and disconnect handlers.

## Integration role
Foundation used by manager and all profile modules; centralizes connection state and operation serialization.

## Risks
- Global `sessions` list + static counters are unsynchronized (main-loop assumption).
- Hardcoded transport lookup to `"Bluetooth"` limits multi-transport extensibility.
- Complex ownership/refcount interplay; teardown order bugs can be subtle under async cancellation.

## Study notes
- Owner disconnect watch (`obc_session_set_owner`) auto-shuts session if owning DBus peer disappears.
- `folder` state is maintained locally and updated through setpath callback chain.
