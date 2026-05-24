## `sources/desktop/glib/gio/gdbusconnection.c` (chunk `00002/00002`)

### Purpose
This chunk covers three core areas of `GDBusConnection` internals:
- UNIX FD-list method-call wrapper (`g_dbus_connection_call_with_unix_fd_list_sync()`).
- Dynamic subtree dispatch/introspection pipeline (register, dispatch, unregister).
- Shared message-bus singleton acquisition (`g_bus_get_sync()`, `g_bus_get()`, `g_bus_get_finish()`).

### Important symbols and configuration
- `g_dbus_connection_call_with_unix_fd_list_sync()`: thin sync wrapper to `..._call_sync_internal()` with `GUnixFDList` in/out support (`#ifdef G_OS_UNIX`).
- Subtree handlers:
  - `handle_subtree_introspect()`
  - `handle_subtree_method_invocation()`
  - `subtree_message_func()` defers work to idle on subtree’s captured `GMainContext`.
- Subtree registration APIs:
  - `g_dbus_connection_register_subtree()`
  - `g_dbus_connection_unregister_subtree()`
- Dispatch controls:
  - `G_DBUS_SUBTREE_FLAGS_DISPATCH_TO_UNENUMERATED_NODES`
  - Standard fallback interfaces: `org.freedesktop.DBus.Introspectable`, `...Properties`, `...Peer`.
- Generic built-in handlers:
  - Ping, GetMachineId, Introspect via `handle_generic_unlocked()`.
- Bus singleton path:
  - `message_bus_get_singleton()`, `get_uninitialized_connection()`
  - Environment dependency: `DBUS_STARTER_BUS_TYPE` for `G_BUS_TYPE_STARTER`.
  - Connection flags include `AUTHENTICATION_CLIENT`, `MESSAGE_BUS_CONNECTION`, and Linux-only `CROSS_NAMESPACE`; `exit-on-close=TRUE`.

### Dependencies
- GLib/GIO primitives: `GDBusMessage`, `GVariant`, `GTask`, `GWeakRef`, `GMainContext`, `GHashTable`, `GCancellable`, `GError`.
- Internal validators/schedulers (called here, defined elsewhere):  
  `validate_and_maybe_schedule_method_call()`, `...property_getset()`, `...property_get_all()`.
- Internal helpers for machine-id and introspection XML generation.

### Integration role
- This is the inbound method-call routing core for exported objects/subtrees:
  - Dispatch order is explicit: exact object → exact subtree → parent subtree → generic DBus handlers → UnknownMethod/Object-not-found error.
- It bridges worker-thread reception to user-thread/main-context execution for subtree vtable callbacks, preserving thread-default context semantics documented by API.
- It also centralizes process-wide bus-connection reuse through weak singletons for session/system/starter buses.

### Risks and edge cases
- Threading/locking boundaries are subtle:
  - Some handlers require `CONNECTION_LOCK`, but subtree callbacks are intentionally deferred to another context.
- Subtree interface inconsistency:
  - If introspection says interface exists but dispatch returns `NULL`, runtime warning and call may fail unexpectedly.
- Registration ID generation uses atomic increment with explicit `TODO: overflow etc.`.
- Behavior changes materially with `DISPATCH_TO_UNENUMERATED_NODES`; can widen dispatch surface.
- Singleton sharing + `exit-on-close=TRUE` means callers may be affected by shared connection lifecycle.
- `G_BUS_TYPE_STARTER` hard-fails when `DBUS_STARTER_BUS_TYPE` is missing/unknown.

### Study notes
- Trace path for a subtree method call: `distribute_method_call()` → `subtree_message_func()` → idle callback → method/property validators/schedulers.
- Compare subtree introspection output composition:
  - User-provided interfaces + auto-added Properties/Introspectable + child nodes + registered subnodes.
- Verify error semantics for:
  - Missing object path vs missing interface.
  - Properties `Get/Set/GetAll` when target interface is absent.
- Follow singleton lifecycle helpers (`_g_bus_get_singleton_if_exists()`, `_g_bus_forget_singleton()`) to understand cache invalidation behavior.
