# Research: sources/desktop/glib/gio/gdbusmethodinvocation.c

Source group: `group-009756-e82b9bab66d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/gdbusmessage.c`

- **Purpose**: Core `GDBusMessage` implementation: message object lifecycle, header/body APIs, wire-format parsing (`new_from_blob`), serialization (`to_blob`), validation, and debug printing.
- **Important symbols/config**:
  - `GMemoryBuffer` + `g_memory_buffer_read_*`/`put_*`: endian-aware byte IO.
  - `G_DBUS_MAX_TYPE_DEPTH` and recursive `parse_value_from_blob()` for D-Bus ↔ `GVariant` conversion.
  - `validate_headers()` enforces D-Bus header type/required-field rules.
  - Size guards: array max `2<<26` (64 MiB), message max `1<<27` (128 MiB), minimum header 16 bytes.
  - Message mutability guard: many setters refuse changes when `locked`.
- **Dependencies**: heavy `GVariant` API, `gdbusutils` validators, `GDBusError`, `GIOError`, optional `GUnixFDList` (`G_OS_UNIX`), gettext/i18n paths.
- **Integration role**: Main protocol boundary for GDBus. Higher-level code builds/inspects `GDBusMessage`; transport uses blobs and FD lists.
- **Risks/edge cases**:
  - `capabilities` arg is mostly TODO in blob APIs (feature gating not fully enforced here).
  - Serializer growth uses `g_nearest_pow()`; comment notes memory waste at large sizes.
  - Many invalid states report warnings/errors but depend on caller behavior (e.g., locked mutation attempts only warn).
  - Recursive parsing/variant handling is complex; depth and signature checks are critical for safety.
- **Study notes**: Trace flows in order: `g_dbus_message_new_from_blob()` → `parse_value_from_blob()` → `validate_headers()`, then reverse via `g_dbus_message_to_blob()` → `append_value_to_blob()`.

## `sources/desktop/glib/gio/gdbusmessage.h`

- **Purpose**: Public API contract for `GDBusMessage`.
- **Important symbols/config**: constructors for call/signal/reply/error; header/body accessors; blob conversion; lock/copy/print; UNIX FD APIs behind `#ifdef G_OS_UNIX`; versioning via `GIO_AVAILABLE_IN_*`.
- **Dependencies**: `giotypes.h` and corresponding implementation in `gdbusmessage.c`.
- **Integration role**: Low-level message API used by `GDBusConnection`, method invocation helpers, and advanced clients/servers.
- **Risks**: API exposes raw header/value manipulation; callers must keep header-signature-body consistency.
- **Study notes**: Compare convenience getters/setters to generic `set_header()`/`get_header()` to understand abstraction layers.

## `sources/desktop/glib/gio/gdbusmethodinvocation.c`

- **Purpose**: Server-side method-call context object (`GDBusMethodInvocation`) and reply/error completion helpers.
- **Important symbols/config**:
  - `_g_dbus_method_invocation_new()` internal constructor captures sender/path/interface/method/message/params.
  - `g_dbus_method_invocation_return_value_internal()` validates returned tuple types against introspection/property semantics (`Get`, `Set`, `GetAll`).
  - “No reply expected” short-circuit handling follows D-Bus recommendations.
  - Error helpers funnel through `g_dbus_method_invocation_return_dbus_error()`.
- **Dependencies**: `GDBusConnection` send path, `GDBusMessage` reply constructors, introspection metadata (`GDBusMethodInfo`/`GDBusPropertyInfo`), `GDBusError`.
- **Integration role**: Bridge from interface-vtable handlers to wire replies, centralizing ownership and validation behavior.
- **Risks/edge cases**:
  - On return-type mismatch it logs warnings and exits without sending success/error reply.
  - `return_dbus_error()` ignores send failures (no error handling branch).
  - API takes ownership of invocation; misuse can cause double-unref patterns in callers.
- **Study notes**: Focus on ownership rules and no-reply semantics; they drive correct handler implementations.

## `sources/desktop/glib/gio/gdbusmethodinvocation.h`

- **Purpose**: Public API for reading invocation metadata and completing calls with values/errors.
- **Important symbols/config**: getter suite, return helpers, UNIX FD return variant, handled/unhandled macros for generated code (`G_DBUS_METHOD_INVOCATION_HANDLED/UNHANDLED`).
- **Dependencies**: `GDBusMessage`, `GDBusConnection`, `GVariant`, `GError`, optional `GUnixFDList`.
- **Integration role**: Primary server callback surface for `register_object()` handlers and generated bindings.
- **Risks**: Completion APIs consume invocation ownership; forgetting this causes lifecycle bugs.
- **Study notes**: Keep method signatures/tuple rules close at hand when implementing handlers.

## `sources/desktop/glib/gio/gdbusnameowning.c`

- **Purpose**: Implements bus-name ownership lifecycle (`g_bus_own_name*`, `g_bus_unown_name`) with callback ordering guarantees.
- **Important symbols/config**:
  - `Client` struct tracks id/state/callbacks/context/connection/subscriptions.
  - Global `map_id_to_client` + `G_LOCK(lock)` for owner registry.
  - `PreviousCall` state machine ensures `name_acquired`/`name_lost` alternation.
  - Subscribes to `NameLost`/`NameAcquired`; performs `RequestName`; optional synchronous `ReleaseName` during unown.
- **Dependencies**: D-Bus daemon interface constants (`DBUS_INTERFACE_DBUS`, etc.), `GDBusConnection` async calls/signals, GLib main-context dispatch.
- **Integration role**: High-level convenience layer for service apps to claim well-known names reliably.
- **Risks/edge cases**:
  - `next_global_id` overflow noted as TODO.
  - `g_bus_unown_name()` may block due to sync `ReleaseName` call.
  - Correct teardown depends on continued main-context iteration (documented).
- **Study notes**: Read `has_connection()`, `request_name_cb()`, `g_bus_unown_name()` together to understand race-avoidance and cleanup.

## `sources/desktop/glib/gio/gdbusnameowning.h`

- **Purpose**: Public API/types for name-owning callbacks and control functions.
- **Important symbols/config**: `GBusAcquiredCallback`, `GBusNameAcquiredCallback`, `GBusNameLostCallback`; callback- and closure-based APIs.
- **Dependencies**: `GDBusConnection`, `GBusType`, `GBusNameOwnerFlags`.
- **Integration role**: Stable entry points for applications and bindings managing well-known bus names.
- **Risks**: Caller must unown using returned ID and keep context running for deferred cleanup callbacks.
- **Study notes**: Semantics differ between `bus_acquired` and `name_acquired`; this matters for when to export objects.

## `sources/desktop/glib/gio/gdbusnamewatching.c`

- **Purpose**: Implements name watching (`g_bus_watch_name*`, `g_bus_unwatch_name`) with appeared/vanished callback sequencing.
- **Important symbols/config**:
  - `Client` state includes `initialized`, `name_owner`, subscriptions, and per-thread `main_context`.
  - Watches `NameOwnerChanged`; optionally triggers `StartServiceByName` (`AUTO_START` flag), then `GetNameOwner`.
  - `dup_client()` protects cross-thread callback paths by ref’ing via global map lookup.
- **Dependencies**: `GDBusConnection` signals/calls, daemon interface methods, GLib atomics/locks/main-context.
- **Integration role**: Consumer-side primitive for proxy lifecycle management based on service availability.
- **Risks/edge cases**:
  - `next_global_id` overflow TODO persists.
  - Async teardown requires main-context iteration for queued destroy notifies.
  - Cancellation/dispatch races are mitigated but still subtle; correctness depends on ref-count discipline.
- **Study notes**: Track initial state logic (`initialized`) to see how spurious early signal handling is avoided.

## `sources/desktop/glib/gio/gdbusnamewatching.h`

- **Purpose**: Public API/types for bus name watching.
- **Important symbols/config**: `GBusNameAppearedCallback`, `GBusNameVanishedCallback`; watch/unwatch callback and closure variants.
- **Dependencies**: `GDBusConnection`, `GBusType`, `GBusNameWatcherFlags`.
- **Integration role**: Standard app-level API for service discovery/reactive behavior.
- **Risks**: As with owning API, caller must unwatch and keep context active long enough for deferred cleanup.
- **Study notes**: Distinguish “vanished because no owner” vs “vanished because connection closed (`connection == NULL`)”.

## `sources/desktop/glib/gio/gdbusobject.c`

- **Purpose**: Base `GDBusObject` interface definition and thin wrappers for virtual methods.
- **Important symbols/config**:
  - Interface signals: `interface-added`, `interface-removed`.
  - Wrapper APIs: `get_object_path()`, `get_interfaces()`, `get_interface()`.
- **Dependencies**: `GDBusInterface` types and `g_dbus_is_interface_name()` validation.
- **Integration role**: Common abstraction for both service-side skeletons and client-side proxies.
- **Risks**: Wrapper functions assume iface vfuncs are implemented by concrete types.
- **Study notes**: This file is mostly ABI scaffolding; behavior lives in implementers (`ObjectProxy`/`ObjectSkeleton`).

## `sources/desktop/glib/gio/gdbusobject.h`

- **Purpose**: Public interface declaration for `GDBusObject`.
- **Important symbols/config**: `GDBusObjectIface` vfunc contract and signal hooks; type macros; exported wrapper APIs.
- **Dependencies**: `GDBusInterface`, `GTypeInterface`.
- **Integration role**: Contract layer used by object managers and object implementations.
- **Risks**: Implementers must return ownership exactly as documented (`transfer full` vs borrowed).
- **Study notes**: Read with `gdbusobjectmanager.*` to see how object collections and per-object interfaces compose.

## `sources/desktop/glib/gio/gdbusobjectmanager.c`

- **Purpose**: Base `GDBusObjectManager` interface scaffolding, signals, and accessor wrappers.
- **Important symbols/config**:
  - Signals: `object-added`, `object-removed`, `interface-added`, `interface-removed`.
  - Uses custom marshallers for two-object signals.
  - Wrapper APIs for object path, object list, single object/interface lookup.
- **Dependencies**: `GDBusObject`, `GDBusInterface`, `gmarshal-internal`, validation helpers (`object_path`, `interface_name`).
- **Integration role**: Shared contract for client (`DBusObjectManagerClient`) and server (`DBusObjectManagerServer`) implementations of `org.freedesktop.DBus.ObjectManager`.
- **Risks**: Like `GDBusObject`, wrappers defer real behavior to implementers; signal consistency depends on those implementations.
- **Study notes**: Useful as event model reference; concrete sync/state management is in manager subclasses.

