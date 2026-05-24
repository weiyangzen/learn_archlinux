# Research: sources/desktop/glib/gio/gdbusconnection.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/glib/gio/gdbusconnection.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/glib/gio/gdbusconnection.c/chunk-4c97d6b57b05-00001-of-00002_research.md` |
| 2 | 262144-302546 | `Docs/researches/chunks/sources/desktop/glib/gio/gdbusconnection.c/chunk-4c97d6b57b05-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4c97d6b57b05-00001-of-00002`

## `sources/desktop/glib/gio/gdbusconnection.c` (CHUNK `00001/00002`)

### Purpose
Implements the core `GDBusConnection` object: connection setup/authentication, message send/receive, request/reply tracking, signal subscription and dispatch, exported object method/property dispatch, lifecycle (`close`, `dispose`, `finalize`), and async/sync public APIs.

### Important Symbols and Configuration
- `struct _GDBusConnection`
  - Core state: `stream`, `auth`, `worker`, `guid`, `bus_unique_name`, `capabilities`, `credentials`.
  - Concurrency: `lock` (general), `init_lock` (initialization), `atomic_flags` (`FLAG_INITIALIZED`, `FLAG_EXIT_ON_CLOSE`, `FLAG_CLOSED`).
  - Routing maps:
    - reply tracking: `map_method_serial_to_task`
    - signal infra: `map_rule_to_signal_data`, `map_id_to_signal_data`, `map_sender_unique_name_to_signal_data_array`
    - exported objects/subtrees: `map_object_path_to_eo`, `map_id_to_ei`, `map_object_path_to_es`, `map_id_to_es`
- Initialization guards:
  - `check_initialized()`, `check_unclosed()` enforce memory barriers + API-state checks.
- Worker callbacks:
  - `on_worker_message_received()`, `on_worker_message_about_to_be_sent()`, `on_worker_closed()`.
- Send/reply flow:
  - `g_dbus_connection_send_message_unlocked()`
  - `g_dbus_connection_send_message_with_reply_unlocked()`
  - `SendMessageData` + timeout/cancel cleanup helpers.
- Signal subscription internals:
  - `SignalData`, `SignalSubscriber`, `WatchedName`
  - well-known-name ownership tracking via `NameOwnerChanged` + `GetNameOwner`.
- Exported object dispatch:
  - `ExportedObject`, `ExportedInterface`, `ExportedSubtree`
  - property handlers (`Get`, `Set`, `GetAll`) and method scheduling via idle callbacks.
- Public API coverage in this chunk:
  - constructors (`new`, `new_sync`, `new_for_address...`)
  - close/flush/call/send/signal subscribe/register object APIs
  - closure-based registration (`register_object_with_closures*`)

### Dependencies
- Internal GIO/GDBus components: `gdbusauth`, `gdbusworker` (via private APIs), `gdbusmessage`, `gdbusaddress`, `gdbuserror`, introspection/method invocation helpers.
- GLib primitives: `GObject`, `GTask`, `GMainContext`, `GSource`, `GHashTable`, `GPtrArray`, atomics, locks.
- Platform-specific:
  - `#ifdef G_OS_UNIX`: Unix FD passing (`GUnixFDList`, `GUnixFDMessage`), `GUnixConnection`, socket non-blocking setup.
  - Windows has weaker lock-assert macro path (`CONNECTION_ENSURE_LOCK` no-op).

### Integration Role
This file is the central runtime hub between transport/auth layers and user-facing D-Bus APIs. It translates raw worker-thread traffic into:
- method reply completion (`GTask` results),
- signal callbacks in subscriber thread-default contexts,
- exported object method/property invocation in registration contexts,
while preserving thread-safe semantics for shared bus connections.

### Risks and Sharp Edges
- High concurrency complexity:
  - strict lock ordering (`init_lock` before `lock`) must be preserved.
  - cross-thread callback scheduling makes lifetime rules subtle.
- Known technical debt/TODOs visible in code:
  - global ID overflow handling not implemented.
  - `map_thread_to_last_serial` cleanup for dead threads not implemented.
- Signal owner tracking robustness depends on bus behavior; code includes compatibility workaround notes (IBus non-compliance).
- Filter callbacks run in worker context and must not block; consuming messages can bypass normal dispatch entirely.
- `exit-on-close` can terminate process via `raise(SIGTERM)` on remote vanish.
- Chunk ends mid-file (`g_dbus_connection_call_with_unix_fd_list_finish`), so later logic is not visible here.

### Study Notes
- Follow lifecycle path first: `initable_init()` → worker creation → worker callbacks → `on_worker_closed()` → `closed` signal scheduling.
- Build a map of “which thread runs what”:
  - worker thread for I/O + preliminary dispatch,
  - user thread-default main contexts for callbacks and destroy notifies.
- Track invariants around `SignalData.shared_name_watcher` and `watched_name` refs; many correctness checks rely on these.
- For exported objects, trace validation-first behavior:
  - introspection-driven method/property signature checks happen before user callback scheduling.

### Chunk 2: `chunk-4c97d6b57b05-00002-of-00002`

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
