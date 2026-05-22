# Research: `sources/base-system/bluez/gdbus/object.c`

## Purpose
Implements service-side object path registration, method dispatch, introspection XML generation, Properties interface handling, ObjectManager support, signal emission validation, and security gate integration.

## Important Symbols and Configuration
- Core state:
  - `generic_data`: per-object-path registry node (interfaces, child objects, pending add/remove/property batches, cached introspection XML).
  - `interface_data`: registered interface descriptors and user-data hooks.
  - Global controls: `global_flags`, `root` object-manager node, `pending` list, debug callback state.
- Dispatch/security:
  - `generic_message` finds interface+method, validates signature, enforces experimental/testing visibility, then privilege checks.
  - `security_table` + `pending_security`; built-in fallback uses Polkit (`polkit_check_authorization`).
- Property subsystem:
  - Implements `org.freedesktop.DBus.Properties` methods (`Get`, async `Set`, `GetAll`).
  - Async property set tracking via `pending_property_set` and IDs (`g_dbus_pending_property_*`).
  - Batched `PropertiesChanged` emission with optional immediate flush flag.
- ObjectManager subsystem:
  - `g_dbus_attach_object_manager` adds `/` ObjectManager interface.
  - Emits `InterfacesAdded` / `InterfacesRemoved` and answers `GetManagedObjects`.
- Message helpers:
  - `g_dbus_create_*`, `g_dbus_send_*`, `g_dbus_emit_signal*` with signature checking and pending flush ordering.

## Dependencies
- libdbus object-path vtable registration APIs.
- GLib lists/idle scheduling.
- `src/shared/util.h` and `polkit.c` authorization entrypoint.
- Shared API declarations in `gdbus.h`.

## Integration Role
This is the server-side core of the helper library. Other BlueZ modules register interfaces through this file and rely on it for correctness of D-Bus ABI, introspection, lifecycle signals, and access control.

## Risks
- High complexity and global mutable state (`root`, `pending`, `security_table`) make behavior sensitive to ordering.
- Relies on deferred idle batching for object/property signals; ordering assumptions can break on refactors.
- Security callback completion leaks can occur if callers never resolve pending IDs.
- Experimental/testing flag gating can cause runtime API surface divergence across deployments.

## Study Notes
- Read along three planes: object tree lifecycle (`object_path_ref/unref`), method dispatch (`generic_message/process_message`), and signal batching (`add_pending/process_changes`).
- `g_dbus_flush()` intentionally flushes pending batched signals before sending arbitrary outgoing messages to preserve message order guarantees.
