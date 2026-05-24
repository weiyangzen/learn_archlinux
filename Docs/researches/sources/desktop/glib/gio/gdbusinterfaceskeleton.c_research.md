# Research: sources/desktop/glib/gio/gdbusinterfaceskeleton.c

Source group: `group-009755-420a3e3a82ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/gdbusdaemon.c`
- **Purpose:** In-process minimal D-Bus daemon implementation (`GDBusDaemon`) for routing messages, tracking clients/names, and implementing core `org.freedesktop.DBus` methods.
- **Important symbols/config:** `IDLE_TIMEOUT_MSEC` (3s shutdown signal delay), `Client`, `NameOwner`, `Name`, match-rule parser (`Match`, `MatchElement`), `filter_function()` + `route_message()` pipeline, `name_replace_owner()/name_release_owner()` ownership transitions.
- **Dependencies:** GLib/GObject (`GHashTable`, `GList`, `GInitable`), GIO D-Bus primitives (`GDBusServer`, `GDBusConnection`, `GDBusMessage`), generated DBus skeleton (`gdbus-daemon-generated.h`), DBus constants from private headers.
- **Integration role:** Bridges raw per-connection traffic and DBus semantics (Hello, RequestName, AddMatch, broadcast signals, owner change signals); exports daemon skeleton on each client connection and uses connection filters for interception.
- **Risks:** Complex manual lifetime/refcount logic (`Name` refs + queue); parser/route correctness is security-sensitive; several methods intentionally unimplemented (SELinux context, pid/user, activation env); potential type-confusion bug in `handle_list_queued_owners()` (queue stores `NameOwner*` but read as `Client*`).
- **Study notes:** Trace call flow `on_new_connection -> client_new -> filter_function(incoming) -> route_message`; separately map name lifecycle (`request/release/replace/queue`) and match-rule evaluation edge cases (`argN`, path namespace, eavesdrop).

## `sources/desktop/glib/gio/gdbusdaemon.h`
- **Purpose:** Private header exposing `GDBusDaemon` type and constructor/address accessors.
- **Important symbols/config:** Type macros (`G_TYPE_DBUS_DAEMON`, casts/checks), `_g_dbus_daemon_new()`, `_g_dbus_daemon_get_address()`, autoptr cleanup.
- **Dependencies:** `gio/gio.h` for base types and `GCancellable`/`GError`.
- **Integration role:** Internal contract used by code instantiating the daemon; keeps daemon API intentionally narrow.
- **Risks:** Internal-style API (`_g_` namespace) is not stability-guaranteed for external consumers.
- **Study notes:** Pair with `.c` to see which properties are construct-only (`address`) and when address becomes final (`g_dbus_server_get_client_address`).

## `sources/desktop/glib/gio/gdbuserror.c`
- **Purpose:** Maps between `GError` domains/codes and D-Bus error names; encodes/decodes remote errors.
- **Important symbols/config:** Static table `g_dbus_error_entries`, global registry under `error_lock`, `g_dbus_error_register_error[_domain]()`, `g_dbus_error_new_for_dbus_error()`, `g_dbus_error_encode_gerror()`, remote-message prefix `"GDBus.Error:"`.
- **Dependencies:** GLib threading/once init/quarks/hash tables; GIO error enums and private DBus initialization.
- **Integration role:** Central translation layer used by message marshaling and method invocation paths to preserve remote error identity across process boundaries.
- **Risks:** Global mutable registries require strict lock discipline; encoded fallback error names are verbose and format-dependent; prefix-based parsing can fail if message shape deviates.
- **Study notes:** Understand three decode paths in `new_for_dbus_error`: registered mapping, encoded unmapped form, fallback `G_IO_ERROR_DBUS_ERROR`.

## `sources/desktop/glib/gio/gdbuserror.h`
- **Purpose:** Public API for DBus error domain and conversion helpers.
- **Important symbols/config:** `G_DBUS_ERROR` macro/quark, `GDBusErrorEntry`, register/unregister APIs, remote error helpers, encode/decode setters.
- **Dependencies:** `gio/giotypes.h`; guarded to be included via `<gio/gio.h>`.
- **Integration role:** Defines stable ABI used by applications, bindings, and internal GDBus code.
- **Risks:** Misuse of domains (using `G_DBUS_ERROR` for local non-remote failures) can blur diagnostics.
- **Study notes:** Pay attention to docs’ domain guidance: remote bus-process errors vs local in-process I/O errors.

## `sources/desktop/glib/gio/gdbusinterface.c`
- **Purpose:** Implements `GDBusInterface` base interface helpers and default behavior wrappers.
- **Important symbols/config:** `G_DEFINE_INTERFACE`, API wrappers `get_info/get_object/dup_object/set_object`; fallback warning when `dup_object` vfunc missing.
- **Dependencies:** `gdbusobject.h`, `gdbusinterface.h`, GObject interface machinery.
- **Integration role:** Common abstraction shared by service-side skeletons and client-side proxies.
- **Risks:** `get_object()` is explicitly not thread-safe; fallback path in `dup_object()` can hide missing vfunc implementations.
- **Study notes:** Compare with `gdbusinterfaceskeleton.c` where this interface is concretely implemented.

## `sources/desktop/glib/gio/gdbusinterface.h`
- **Purpose:** Public interface definition for `GDBusInterface`.
- **Important symbols/config:** `GDBusInterfaceIface` vfuncs (`get_info`, `get_object`, `set_object`, `dup_object`), type macros, API declarations.
- **Dependencies:** `gio/giotypes.h`.
- **Integration role:** ABI contract for any type implementing DBus interface semantics in GIO.
- **Risks:** Implementers that omit/weakly implement `dup_object` may create threading hazards.
- **Study notes:** The vfunc split is key: borrowed object (`get_object`) vs owned/thread-safe (`dup_object`).

## `sources/desktop/glib/gio/gdbusinterfaceskeleton.c`
- **Purpose:** Abstract service-side base class handling export/unexport, method dispatch, authorization signaling, and multi-connection registration.
- **Important symbols/config:** Private lock/state (`connections`, `object_path`, `flags`, `hooked_vtable`), `g-authorize-method` signal, `method_dispatch` vfunc (since 2.88), threaded dispatch via `GTask`, intercept wrapper `skeleton_intercept_handle_method_call`.
- **Dependencies:** `GDBusConnection`, `GDBusMethodInvocation`, `GDBusObjectSkeleton`, `GTask`, marshallers, internal helpers.
- **Integration role:** Core runtime used by generated skeletons; wraps subclass vtable to inject authorization and threading policy before invoking real method handlers.
- **Risks:** Concurrency complexity (lock + cross-thread invocation/context hopping); export/unexport precondition assertions can crash misuse paths; lifecycle depends on correct weak-pointer/object linkage.
- **Study notes:** Follow fast path optimization in `method_dispatch_real()` (no handlers + no thread flag) versus async threaded path.

## `sources/desktop/glib/gio/gdbusinterfaceskeleton.h`
- **Purpose:** Public class definition/API for service-side skeleton export and dispatch control.
- **Important symbols/config:** `GDBusInterfaceSkeletonClass` vfuncs (`get_info`, `get_vtable`, `get_properties`, `flush`, `method_dispatch`), flags property `g-flags`, export APIs and connection query APIs.
- **Dependencies:** `gdbusconnection.h`, `giotypes.h`.
- **Integration role:** Extension point for generated/manual skeleton subclasses and consumers exporting interfaces.
- **Risks:** API misuse around multi-export invariants (same object path across connections) can trigger runtime failures.
- **Study notes:** `method_dispatch` hook is the modern customization point for scheduling/authorization behavior.

## `sources/desktop/glib/gio/gdbusintrospection.c`
- **Purpose:** Owns introspection metadata structures, ref/unref logic, XML generation, XML parsing, and optional lookup caches.
- **Important symbols/config:** Boxed types for all introspection structs, `ParseData` state machine around `GMarkup`, `g_dbus_node_info_new_for_xml()`, generators (`*_generate_xml`), cache (`InfoCacheEntry`, build/release, locked lookups).
- **Dependencies:** GLib containers (`GPtrArray`, `GSList`, `GHashTable`), `GMarkup` parser, GString utilities.
- **Integration role:** Foundation for runtime introspection handling (`Introspect` responses), generated-code metadata, and fast lookup of method/signal/property descriptors.
- **Risks:** Parser accepts only GMarkup-compatible XML subset; heavy manual memory choreography; cache requires explicit build/release pairing to avoid stale assumptions.
- **Study notes:** Key parser invariant: exactly one top-level `<node>`; review direction handling for `<arg>` and auto-generated arg names (`arg_N`).

## `sources/desktop/glib/gio/gdbusintrospection.h`
- **Purpose:** Public data model/API for D-Bus introspection metadata.
- **Important symbols/config:** Struct layouts for annotation/arg/method/signal/property/interface/node info; lookup/generate/parse/refcount APIs; boxed `GType` macros.
- **Dependencies:** `gio/giotypes.h`, include guard forcing `<gio/gio.h>`.
- **Integration role:** Shared ABI across codegen, proxies/skeletons, and applications that parse or emit introspection XML.
- **Risks:** Struct fields are public; accidental mutation while cached or shared can break assumptions.
- **Study notes:** `ref_count == -1` convention indicates static allocation and changes unref semantics.

## `sources/desktop/glib/gio/gdbusmenumodel.c`
- **Purpose:** Implements `GDBusMenuModel`, a `GMenuModel` proxy backed by remote `org.gtk.Menus` over D-Bus.
- **Important symbols/config:** Three-level singleton hierarchy (`GDBusMenuPath` -> `GDBusMenuGroup` -> `GDBusMenuModel`), group state machine (`OFFLINE/PENDING/ONLINE`), activation counters, remote `Start/End` calls, change signal handler for `(a(uuuuaa{sv}))`.
- **Dependencies:** GIO D-Bus calls/subscriptions, `GMenuModel`, `gmenuexporter.h` limits (`G_MENU_EXPORTER_MAX_SECTION_SIZE`), GLib hashtables/sequences.
- **Integration role:** Lazy, context-bound menu synchronization layer; only activates remote watching when model data is actually queried.
- **Risks:** Strict thread-default-main-context affinity; untrusted remote change payloads require bounds/type checks (present, but still critical); asynchronous state transitions are subtle and easy to regress.
- **Study notes:** Track lifecycle transitions in comments + code (`activate/deactivate/start_ready/go_offline`) to understand why duplicate `Start` calls are avoided.

## `sources/desktop/glib/gio/gdbusmenumodel.h`
- **Purpose:** Public API surface for obtaining a `GDBusMenuModel`.
- **Important symbols/config:** Type macros and `g_dbus_menu_model_get(connection, bus_name, object_path)`.
- **Dependencies:** `gdbusconnection.h`.
- **Integration role:** Entry point consumers use to bind UI menu models to remote exported menu trees.
- **Risks:** Caller must respect context/thread rules documented in `.c`; violating them can cause hard-to-debug signal/callback behavior.
- **Study notes:** `bus_name` may be `NULL` only for non-bus connections with no unique name, matching runtime precondition in implementation.

