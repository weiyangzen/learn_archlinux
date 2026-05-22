# Research: `sources/base-system/bluez/src/gatt-client.c`

## Purpose
Implements BlueZ's remote GATT client object model export: it maps a connected peer's GATT DB into D-Bus `org.bluez.GattService1`, `GattCharacteristic1`, and `GattDescriptor1` objects and brokers read/write/notify operations between D-Bus callers and ATT/GATT procedures.

## Important Symbols and Flow
- Core types: `btd_gatt_client`, `service`, `characteristic`, `descriptor`, `notify_client`, `async_dbus_op`, `sock_io`.
- D-Bus method handlers:
  - Descriptors: `ReadValue`, `WriteValue`.
  - Characteristics: `ReadValue`, `WriteValue`, `AcquireWrite`, `AcquireNotify`, `StartNotify`, `StopNotify`.
- Async operation aggregator: `async_dbus_op_*` coalesces duplicate requests and fans out replies to queued D-Bus messages.
- Export path creation:
  - Services: `service_create()`
  - Characteristics: `characteristic_create()`
  - Descriptors: `descriptor_create()`
- Runtime update hooks:
  - `btd_gatt_client_ready()`, `..._connected()`, `..._disconnected()`, `..._service_added()`, `..._service_removed()`.
- EATT support path: `btd_gatt_client_eatt_connect()` opens additional ATT bearers up to configured channel count.

## Dependencies
- BlueZ shared stack: `src/shared/att.h`, `gatt-db.h`, `gatt-client.h`, `queue.h`, `io.h`.
- Device/adapter internals: `device.h`, `adapter.h`, `btd.h`.
- D-Bus glue: `gdbus/gdbus.h`, `dbus-common.h`.
- Global policy knobs from `btd_opts` (notably `gatt_export`, `gatt_channels`, `gatt_mtu`).

## Integration Role
This is the client-side bridge used after remote service discovery. It is tightly coupled to `btd_device` lifecycle and exposes the discovered remote ATT database to applications via stable object paths under the device path.

## Risks and Edge Cases
- Complex lifetime rules: object unregistration can race with in-flight async reads/writes/notify sessions.
- Socket-acquire path (`AcquireWrite`/`AcquireNotify`) depends on proper fd and disconnect handling; leaks or stale locks would break API behavior.
- Policy gate for claimed services (`ExportClaimedServices=read-only`) can deny writes unexpectedly for callers if plugin ownership is not understood.
- Notification accounting (`notify_id`, `ntfy` state, reconnect re-registration) is subtle and sensitive to disconnect timing.

## Study Notes
- Read in this order for comprehension: object model structs -> method tables -> async op helpers -> notify machinery -> service export/unexport -> lifecycle entrypoints.
- `create_gatt_dbus_error()` is the ATT-to-D-Bus semantic mapping focal point.
- Included-services update is a second pass (`update_included_services`) after service export.
