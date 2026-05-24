# Research: sources/base-system/dbus/dbus/dbus-connection.c

Source group: `group-001420-36e810985ad3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/dbus/dbus-connection.c`

- Purpose: Core implementation of `DBusConnection` lifecycle, I/O, message queues, dispatch, pending-reply tracking, filter/object-path routing, and main-loop integration hooks.
- Important symbols/configuration:
  - Locking and invariants: `CONNECTION_LOCK`, `SLOTS_LOCK`, `HAVE_LOCK_CHECK`, `dispatch_acquired`, `io_path_acquired`, plus separate mutex/condvar pairs for dispatch and transport I/O paths.
  - Central state: `struct DBusConnection` fields for incoming/outgoing queues, `pending_replies` hash, watch/timeout lists, object tree, shared-connection metadata (`shareable`, `server_guid`), disconnect flags.
  - Dispatch/status machinery: `_dbus_connection_get_dispatch_status_unlocked()`, `_dbus_connection_update_dispatch_status_and_unlock()`, `dbus_connection_dispatch()`.
  - Send/reply pipeline: preallocation (`DBusPreallocatedSend`), `dbus_connection_send*`, pending-call attach/detach, blocking wait path (`_dbus_connection_block_pending_call`).
  - Built-in protocol handling: peer-interface filter (`Ping`, `GetMachineId`) via `_dbus_connection_peer_filter_unlocked_no_update`.
- Dependencies:
  - Heavy coupling to transport (`dbus-transport.*`) for auth, socket I/O, queueing raw bytes, limits, credentials, FD passing.
  - Uses low-level utilities: lists, hash tables, atomics, counters, object tree, pending-call internals, watch/timeout lists, thread primitives.
  - Integrates with bus-layer shared-connection tracking (`_dbus_bus_notify_shared_connection_disconnected_unlocked`).
- Integration role:
  - Acts as the boundary between wire transport and application-facing API in `dbus_connection_*`.
  - Coordinates three flows: read/write on transport, enqueue/dequeue message objects, dispatch to pending calls/filters/object handlers.
  - Provides main-loop adapters (watches/timeouts/wakeup callback) while also supporting synchronous/blocking APIs.
- Risks / sharp edges:
  - Intentional lock-held callbacks for watch/timeout updates can deadlock if app calls connection APIs inside those callbacks (explicitly documented in comments).
  - Complex unlock/relock paths around pending-call finalization and dispatch increase reentrancy/concurrency risk.
  - Borrow/pop/dispatch semantics are subtle; misuse can cause unexpected ordering or stalled dispatch.
  - Shared/private close semantics are strict; closing shared connections is considered application bug.
- Study notes:
  - Trace a full method call path: `dbus_connection_send_with_reply` -> pending hash/timeout -> incoming reply matching in dispatch/blocking path.
  - Read disconnect flow carefully: transport disconnect, synthesized local `Disconnected` signal enqueue, shared-connection removal timing.
  - Map lock ownership transitions in `_dbus_connection_do_iteration_unlocked`, `_dbus_connection_acquire_dispatch`, and `_dbus_connection_update_dispatch_status_and_unlock`.

## `sources/base-system/dbus/dbus/dbus-connection.h`

- Purpose: Public API contract for `DBusConnection`, watch/timeout integration, send/dispatch operations, object-path registration, connection metadata/security queries, and per-connection data slots.
- Important symbols/configuration:
  - Public opaque types: `DBusConnection`, `DBusPendingCall`, `DBusPreallocatedSend`, `DBusWatch`, `DBusTimeout`.
  - Key enums: `DBusWatchFlags`, `DBusDispatchStatus`.
  - Callback typedefs: watch/timeout add-remove-toggle, dispatch-status notify, wakeup, auth predicates, filter handler, pending notify, object-path vtable callbacks.
  - API groups: open/close/ref, send/send-with-reply/blocking reply, dispatch/read-write, filter management, object path register/unregister/list, limits (`max_message_size`, received size/fds), FD/socket getters, user/credential-related queries.
- Dependencies:
  - Includes core public headers: errors, macros, memory, message, shared.
  - Compile-visibility and include discipline via `DBUS_INSIDE_DBUS_H` / `DBUS_COMPILATION` guard and `DBUS_EXPORT`.
- Integration role:
  - Defines the stable ABI surface that applications and bindings consume.
  - Encodes threading and event-loop integration model through callback signatures and dispatch/status APIs.
- Risks / sharp edges:
  - API exposes both high-level dispatch and low-level pop/borrow interfaces; mixing them incorrectly can break handler expectations.
  - Some APIs have platform-conditional behavior (UNIX/Windows FD/user identity) that callers must handle defensively.
  - Timeouts and dispatch callbacks are powerful but easy to misuse reentrantly if caller ignores docs.
- Study notes:
  - Treat this header as the canonical map of intended usage; cross-reference each major API to `.c` implementation for lock and callback behavior.
  - Pay attention to docs around shared vs private connections and blocking calls; they define correctness constraints more than type signatures do.

