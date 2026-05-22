# Research: `sources/base-system/bluez/gdbus/gdbus.h`

## Purpose
Primary public API contract for BlueZ's internal GDBus helper layer. It defines the service-side registration API, client/proxy API, watch API, security hooks, and utility helpers for creating/sending D-Bus messages.

## Important Symbols and Configuration
- Core table types:
  - `GDBusMethodTable`, `GDBusSignalTable`, `GDBusPropertyTable`, `GDBusSecurityTable`.
- Callback typedefs:
  - Service side: `GDBusMethodFunction`, property getter/setter/existence callbacks, security callbacks.
  - Client side: `GDBusClientFunction`, `GDBusProxyFunction`, `GDBusPropertyFunction`, method return/setup callbacks.
- Feature flags:
  - Global: `G_DBUS_FLAG_ENABLE_EXPERIMENTAL`, `G_DBUS_FLAG_ENABLE_TESTING`.
  - Per-method/signal/property security flags including async, noreply, deprecated, testing, experimental.
- Declarative macros:
  - `GDBUS_METHOD`, `GDBUS_ASYNC_METHOD`, `GDBUS_SIGNAL`, `GDBUS_ARGS(...)`, etc. used by object registration code.
- Major API groups:
  - Bus/mainloop setup: `g_dbus_setup_bus`, `g_dbus_setup_private`, `g_dbus_set_disconnect_function`.
  - Object/interface management: `g_dbus_register_interface`, `g_dbus_unregister_interface`, object manager attach/detach.
  - Message helpers: create/send reply/error/signal variants.
  - Watch layer: service/signal/properties/disconnect watches.
  - Client/proxy layer: `g_dbus_client_new*`, proxy property/method helpers.

## Dependencies
- Directly includes `dbus/dbus.h` and `glib.h`.
- Depends on all implementation units in this directory (`mainloop.c`, `object.c`, `watch.c`, `client.c`, `polkit.c`).

## Integration Role
Acts as the single shared ABI between BlueZ daemon modules and this helper library. Implementation files consume the structures/macros declared here and expose behavior through this API.

## Risks
- Heavy varargs usage (`*_reply`, `*_error`, property dict setters) can hide signature/type mistakes until runtime.
- Thread-safety is not explicit in the header; consumers may incorrectly assume operations are safe across threads.
- Flag semantics (experimental/testing visibility) can subtly alter exported interfaces depending on global settings.

## Study Notes
- Read this file first when onboarding: it defines the conceptual map of service-side vs client-side flows.
- The `GDBUS_*` initializer macros are critical for understanding how `object.c` validates and emits introspection/signals.
