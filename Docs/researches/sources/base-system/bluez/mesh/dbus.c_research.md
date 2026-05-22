# Research: sources/base-system/bluez/mesh/dbus.c

## Purpose
Implements mesh daemon D-Bus bootstrap and helper logic, including mesh error-to-D-Bus mapping and timeout-enforced RPC sending.

## Important symbols/config
- Global bus handle via `dbus_get_bus`.
- `error_table[]` maps `enum mesh_error` to `org.bluez.mesh.Error.*` names.
- `dbus_init` wires up `mesh_dbus_init`, `node_dbus_init`, `manager_dbus_init`.
- `dbus_send_with_timeout` builds cancellable request state (`send_info`) with timeout callback.

## Dependencies
- ELL D-Bus + timeout APIs.
- Mesh/node/manager init entrypoints.

## Integration role
Shared glue enabling all daemon D-Bus interfaces and robust request timeout behavior.

## Risks
- Comment warns enum/table order must stay synchronized; drift causes wrong error names.
- Timeout path sends callback with `NULL` message, callers must handle it.

## Study notes
Use this file as canonical error semantics for external D-Bus clients.
