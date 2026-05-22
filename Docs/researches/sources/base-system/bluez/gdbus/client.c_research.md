# Research: `sources/base-system/bluez/gdbus/client.c`

## Purpose
Provides high-level client-side object/proxy abstraction over D-Bus services, including ObjectManager discovery, property cache management, and typed method/property helper calls.

## Important Symbols and Configuration
- Timeout constant:
  - `METHOD_CALL_TIMEOUT` = 300 seconds for proxy method calls with reply.
- Core structs:
  - `GDBusClient`: service identity, watches, callback hooks, match rules, proxy list, managed-object pending calls.
  - `GDBusProxy`: object path/interface, property hash, properties watch, pending `GetAll` call.
  - `prop_entry`: cached property payload (`name`, D-Bus type, copied message).
- Key workflows:
  - Match rule management via `modify_match(AddMatch/RemoveMatch)`.
  - Initial sync via `GetManagedObjects`, plus `InterfacesAdded/InterfacesRemoved` signal handling.
  - Per-proxy property updates from `PropertiesChanged` and on-demand `Get`/`GetAll`.
- Public API highlights:
  - Client lifecycle/config: `g_dbus_client_new*_ref/unref`, watcher setter APIs.
  - Proxy lifecycle: `g_dbus_proxy_new/ref/unref`, lookup helpers.
  - Property operations: get cached, refresh, set basic/dict/array.
  - Method calls: `g_dbus_proxy_method_call` with optional setup and async callback.

## Dependencies
- Depends on `watch.c` for all bus watches.
- Depends on message helper APIs from `object.c` (`g_dbus_send_message*`, dict append helpers declared in header).
- Uses GLib lists/hash tables and libdbus iter/message primitives.

## Integration Role
Represents the consumer-facing side of this helper library for monitoring remote services and manipulating remote objects with local proxy semantics.

## Risks
- Property cache stores copied messages; stale cache windows exist until refresh/signals arrive.
- Manual reference counting (`__sync_*` atomics) plus callback-driven teardown is fragile under misuse.
- A likely bug exists in `refresh_properties`: loop uses `GDBusProxy *proxy = list->data` instead of `l->data`, so only head element may be used correctly.
- Large varargs setters (`g_dbus_proxy_set_property_dict`) are flexible but easy to misuse.

## Study Notes
- `proxy->pending` gates whether `proxy_added` callback fires immediately vs after initial property load.
- `start_service()` forces service activation when creating a proxy before service availability.
