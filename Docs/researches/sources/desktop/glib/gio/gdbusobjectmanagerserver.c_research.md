# Research: sources/desktop/glib/gio/gdbusobjectmanagerserver.c

Source group: `group-009757-70a45e2d4cf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/gdbusobjectmanager.h`
- **Purpose:** Defines `GDBusObjectManager` interface contract for enumerating and looking up D-Bus objects/interfaces, plus lifecycle signals.
- **Important symbols/config:** `GDBusObjectManagerIface` vfuncs (`get_object_path`, `get_objects`, `get_object`, `get_interface`); signals (`object-added/removed`, `interface-added/removed`); type macros and `g_dbus_object_manager_*()` API.
- **Dependencies:** `gio/giotypes.h`; relies on `GDBusObject` and `GDBusInterface` types.
- **Integration role:** Common abstraction implemented by both client and server managers so consumers can use one API shape.
- **Risks:** Ownership conventions are important (`get_objects` returns `GList*` of refs in implementations); interface implementers must emit signals coherently with internal state.
- **Study notes:** This is the central interface layer; behavior guarantees come from concrete implementations, not this header.

### `sources/desktop/glib/gio/gdbusobjectmanagerclient.c`
- **Purpose:** Implements `GDBusObjectManagerClient` (client-side cache/proxy manager for remote `org.freedesktop.DBus.ObjectManager`).
- **Important symbols/config:**  
  - Private state: connection/name/name_owner/object path, map `object_path -> GDBusObjectProxy`, `control_proxy`, signal subscription IDs, cancellable, lock.  
  - Constructors: sync/async variants for connection or bus type.  
  - Signal bridge: `signal_cb()`, `on_control_proxy_g_signal()`, `on_notify_g_name_owner()`.  
  - Cache population/removal: `process_get_all_result()`, `add_interfaces()`, `remove_interfaces()`.  
  - Match rule optimization: `path_namespace` AddMatch fallback if unsupported.
- **Dependencies:** `GDBusProxy`, `GDBusObjectProxy`, `GDBusConnection`, `GInitable/GAsyncInitable`, private helpers (`_g_dbus_object_proxy_add_interface/remove_interface`), constants from `gdbusprivate.h`.
- **Integration role:** Core client synchronization engine; keeps local object/interface proxies in sync with remote owner transitions and ObjectManager signals; emits high-level convenience signals on manager.
- **Risks:**  
  - Concurrency and lifecycle complexity (weak refs, lock boundaries, async callbacks during disposal).  
  - Signal fallback without `path_namespace` can subscribe to all owner signals (wasteful).  
  - Correct name-owner transition ordering is subtle and critical for race avoidance guarantees.
- **Study notes:** Key design point is strict sequencing around `name-owner` and synthesized add/remove events to avoid mixed-old/new-owner proxy state.

### `sources/desktop/glib/gio/gdbusobjectmanagerclient.h`
- **Purpose:** Public API/type declaration for `GDBusObjectManagerClient`.
- **Important symbols/config:** Class signals `interface-proxy-signal` and `interface-proxy-properties-changed`; constructor/finish APIs; getters for connection/flags/name/name-owner.
- **Dependencies:** `gio/giotypes.h`; links to types like `GDBusConnection`, `GDBusObjectManager`, `GDBusProxyTypeFunc`.
- **Integration role:** Consumer-facing entry point to instantiate and observe client-side object-manager state.
- **Risks:** API users must choose sync vs async constructors carefully; `get_name_owner()` returns allocated string (ownership differs from other getters).
- **Study notes:** Header mirrors behavior implemented in `.c`; signal semantics are convenience fan-out from managed proxies.

### `sources/desktop/glib/gio/gdbusobjectmanagerserver.c`
- **Purpose:** Implements `GDBusObjectManagerServer` for exporting object hierarchies and serving standard `GetManagedObjects` + `InterfacesAdded/Removed`.
- **Important symbols/config:**  
  - `RegistrationData` per object (`map_iface_name_to_iface`, exported state).  
  - Manager private map `object_path -> RegistrationData`.  
  - Path validation via `is_valid_child_object_path()`.  
  - Export/unexport flow: `g_dbus_object_manager_server_export[_uniquely]`, `_unexport_unlocked`, `export_all/unexport_all`.  
  - Introspection/vtable statics for ObjectManager method/signal metadata.
- **Dependencies:** `GDBusObjectSkeleton`, `GDBusInterfaceSkeleton`, `GDBusConnection`, introspection/method invocation APIs, private constants (`DBUS_INTERFACE_OBJECT_MANAGER`).
- **Integration role:** Server-side peer of `GDBusObjectManagerClient`; standardizes bulk state fetch and incremental topology updates.
- **Risks:**  
  - Locking around object/interface map and signal emission order must stay consistent.  
  - Root-path (`/`) compatibility quirk is intentionally tolerated though not spec-ideal.  
  - Export failures are warning-based; partial export state is possible if interfaces fail.
- **Study notes:** Strong emphasis on spec-shaped object tree (`manager path + '/'` children), with backward-compatible exception handling.

### `sources/desktop/glib/gio/gdbusobjectmanagerserver.h`
- **Purpose:** Public API/type declaration for `GDBusObjectManagerServer`.
- **Important symbols/config:** `new`, `set/get_connection`, `export`, `export_uniquely`, `is_exported`, `unexport`.
- **Dependencies:** `gio/giotypes.h`; object skeleton and connection types.
- **Integration role:** Public control surface for publishing managed object hierarchies.
- **Risks:** Caller must maintain valid child object paths and connection lifecycle expectations.
- **Study notes:** Minimal API; most behavior detail (signals/export internals) is in `.c`.

### `sources/desktop/glib/gio/gdbusobjectproxy.c`
- **Purpose:** Implements client-side `GDBusObjectProxy` as a container of interface proxies for one remote object path.
- **Important symbols/config:**  
  - Private state: lock, `map_name_to_iface`, `object_path`, `connection`.  
  - Implements `GDBusObject` iface (`get_object_path`, `get_interface`, `get_interfaces`).  
  - Internal mutators: `_g_dbus_object_proxy_add_interface()` and `_remove_interface()`, emitting `interface-added/removed`.
- **Dependencies:** `GDBusProxy`, `GDBusConnection`, `gdbusprivate.h` internal declarations.
- **Integration role:** Building block used by `GDBusObjectManagerClient` cache; per-object interface namespace + change signals.
- **Risks:** Internal add/remove emits replacement events; incorrect usage can produce duplicate/removal ordering surprises.
- **Study notes:** Thread-safe map access with explicit ref management; public API is intentionally small.

### `sources/desktop/glib/gio/gdbusobjectproxy.h`
- **Purpose:** Public API/type declaration for `GDBusObjectProxy`.
- **Important symbols/config:** `g_dbus_object_proxy_new()`, `g_dbus_object_proxy_get_connection()`.
- **Dependencies:** `gio/giotypes.h`.
- **Integration role:** Lets callers construct/access object proxies directly (though typical flow is via object-manager client).
- **Risks:** Direct construction requires caller to populate/manage interfaces separately; most users should rely on manager client.
- **Study notes:** Mostly type boilerplate plus two APIs.

### `sources/desktop/glib/gio/gdbusobjectskeleton.c`
- **Purpose:** Implements server-side `GDBusObjectSkeleton` as mutable group of interface skeletons.
- **Important symbols/config:**  
  - Private state: lock, object path, `map_name_to_iface`.  
  - Interface management: `add_interface`, `remove_interface`, `remove_interface_by_name`.  
  - Authorization signal: `authorize-method` with accumulator `_g_signal_accumulator_false_handled`; default allows all.  
  - `flush()` forwards to each interface skeleton.
- **Dependencies:** `GDBusInterfaceSkeleton`, `GDBusMethodInvocation`, `GDBusObject` interface, private helper declaration for auth-handler presence.
- **Integration role:** Server object unit exported by `GDBusObjectManagerServer`; emits interface add/remove changes consumed by manager.
- **Risks:**  
  - TODO indicates object path mutation while exported is not blocked.  
  - Remove-by-instance validates pointer identity; mismatch logs warnings.
- **Study notes:** Symmetric counterpart to object proxy, but for exported skeleton interfaces and authorization chaining.

### `sources/desktop/glib/gio/gdbusobjectskeleton.h`
- **Purpose:** Public API/type declaration for `GDBusObjectSkeleton`.
- **Important symbols/config:** constructors, interface add/remove methods, `flush`, `set_object_path`, `authorize_method` class hook.
- **Dependencies:** `gio/giotypes.h`.
- **Integration role:** API surface for creating/modifying exportable D-Bus object skeletons.
- **Risks:** `set_object_path` is public and writable; caller discipline needed when object is managed/exported.
- **Study notes:** Defines extension point (`authorize_method`) that object-manager/server machinery can leverage.

### `sources/desktop/glib/gio/gdbusprivate.c`
- **Purpose:** Internal GDBus runtime utilities; this excerpt centers on worker thread I/O engine, message read/write/flush/close orchestration, debug plumbing, and platform helpers.
- **Important symbols/config:**  
  - `GDBusWorker` state machine (`output_pending`: write/flush/close), read/write locks, queues, cancellable, callbacks.  
  - Shared thread infra (`SharedThreadData`, `_g_dbus_shared_thread_ref`).  
  - Async transport handlers (`_g_dbus_worker_do_read_cb`, `continue_writing`, `write_message_*`, `ostream_flush_cb`, `iostream_close_cb`).  
  - Debug flags from `G_DBUS_DEBUG` and print lock helpers.  
  - Utilities: `_g_dbus_compute_complete_signature`, `_g_dbus_hexdump`, `_g_dbus_get_machine_id`, `_g_dbus_enum_to_string`, `_g_dbus_hexencode`.
- **Dependencies:** Broad GLib/GIO stack (`GTask`, streams, sockets), Unix FD passing (`GUnixFDMessage`) and Win32 autolaunch codepaths, `gdbusmessage` encoding/decoding APIs.
- **Integration role:** Low-level transport and lifecycle backbone used by `GDBusConnection` and thus higher-level proxy/object-manager layers.
- **Risks:**  
  - High concurrency complexity; ordering bugs can cause deadlocks, dropped callbacks, or close/flush races.  
  - Partial writes + fd-passing branches are platform-sensitive.  
  - Shared thread currently not fully torn down (`_g_dbus_shared_thread_unref` TODO path disabled).
- **Study notes:** This is internal ABI; behavior is optimized for non-blocking callbacks and strict serialization on a shared private main context.

### `sources/desktop/glib/gio/gdbusprivate.h`
- **Purpose:** Internal header exposing private constants, worker APIs, debug helpers, and cross-module internals.
- **Important symbols/config:**  
  - D-Bus standard constants (`DBUS_SERVICE_DBUS`, `DBUS_INTERFACE_*`, error names, name flags/replies).  
  - `GDBusWorker` API (`_new`, `_send_message`, `_flush_sync`, `_close`, `_stop`, `_unfreeze`).  
  - Internal hooks: `_g_dbus_initialize`, debug predicates, object-proxy/skeleton internal mutators, method invocation constructor, bus singleton helpers.
- **Dependencies:** `gio/giotypes.h`; references many internal types (`GDBusMessage`, `GTask`, `GDBusObjectSkeleton`, etc.).
- **Integration role:** Private contract tying together `gdbusconnection`, object manager/proxy/skeleton internals, and platform-specific helpers.
- **Risks:** Not stable public API; misuse outside internal modules could break across versions.
- **Study notes:** Useful map for tracing cross-file internal calls and understanding where public API boundaries end.

