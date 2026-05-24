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
