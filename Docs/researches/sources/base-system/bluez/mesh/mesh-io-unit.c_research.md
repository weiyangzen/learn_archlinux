# Research: sources/base-system/bluez/mesh/mesh-io-unit.c

## Purpose
Implements `MESH_IO_TYPE_UNIT_TEST`, a local Unix datagram socket based IO backend used for controlled testing rather than controller hardware.

## Important Symbols
- `struct mesh_io_private`: socket fd, `l_io` watcher, local RX/TX queues, dbus unique-name cache.
- `incoming()`: reads test frames and dispatches to registered callbacks; special 1-byte `0x00` probe returns DBus unique name.
- `unit_init()` / `unit_destroy()`: socket lifecycle + handler setup/teardown.
- `send_tx()` / `tx_worker()` / `tx_to()`: same timing model as MGMT backend but sends directly via `send()`.
- `mesh_io_unit`: exported backend vtable.

## Dependencies
- Unix sockets (`AF_LOCAL`), libell IO/timeouts/queues.
- `dbus_get_bus()` and `GetId` call for unique-name reporting.

## Integration Role
- Selected by `mesh_io_new()` when `MESH_IO_TYPE_UNIT_TEST` is requested.
- Provides deterministic local loop for mesh upper layers without Bluetooth controller.

## Risks / Observations
- `recv_register()` / `recv_deregister()` are stubbed and always return true; no backend-specific scan management.
- `free_socket()` calls `close()`/`unlink()` unconditionally; partial init failures rely on fd/path being valid.
- Input format assumptions in `incoming()` are implicit (first byte interpreted as control marker).

## Study Notes
- Useful for integration testing of mesh logic above IO scheduling without MGMT dependencies.
- TX delay/randomization behavior mirrors production backend, so timing logic can be tested here.
