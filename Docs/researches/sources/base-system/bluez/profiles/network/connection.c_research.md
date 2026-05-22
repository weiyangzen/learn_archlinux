# Research: `sources/base-system/bluez/profiles/network/connection.c`

## Purpose
Implements device-side PAN peer handling and D-Bus `org.bluez.Network1` interface. Manages outgoing PAN connections, connection state transitions, and property exposure (`Connected`, `Interface`, `UUID`).

## Important Symbols and Behavior
- Constants:
- `NETWORK_PEER_INTERFACE = "org.bluez.Network1"`.
- `BNEP_INTERFACE = "bnep%d"`.
- `conn_state` enum: `CONNECTED`, `CONNECTING`, `DISCONNECTED`.
- Data structures:
- `network_peer`: one Bluetooth device + list of service-specific `network_conn` entries.
- `network_conn`: per-service runtime (state, bnep session, pending D-Bus message, disconnect watch id).
- Core helpers:
- `get_pan_srv_id`: maps `panu/nap/gn` or PAN UUID strings to `BNEP_SVC_*`.
- `find_peer`, `find_connection_by_state`.
- Async callbacks:
- `connect_cb`: L2CAP channel established, then creates BNEP session.
- `bnep_conn_cb`: BNEP setup result; emits D-Bus property changes and installs disconnect watch.
- `bnep_disconn_cb`: handles runtime disconnect completion and state reset.
- D-Bus methods:
- `Connect(uuid)`: validates UUID/service, triggers `connection_connect`, replies async.
- `Disconnect()`: disconnects first active connection for the peer.
- Service hooks:
- `connection_register`/`connection_unregister`: attach/detach per-service connection data and register/unregister `Network1` interface per device.
- `connection_connect`/`connection_disconnect`: profile-level connect/disconnect entry points used by BlueZ core and D-Bus methods.

## Dependencies
- BlueZ core: adapter/device/profile/service/error/dbus-common APIs.
- GLib and GDBus tables/method dispatch.
- BT I/O (`bt_io_connect`) for L2CAP BNEP PSM.
- Local BNEP module (`bnep_new`, `bnep_connect`, `bnep_disconnect`, `bnep_free`).

## Integration Role
Acts as the client-side bridge between BlueZ service model and BNEP transport. `manager.c` wires this module as `device_probe/connect/disconnect` handlers for PAN-related profiles.

## Risks and Observations
- `connection_connect` computes `id` for logging only; transport role actually comes from `nc->id` in `connect_cb`.
- Multi-service peer handling chooses first matching connection for some operations; behavior is simple but can be ambiguous if multiple PAN roles are concurrently relevant.
- Failures are often normalized to `-EIO`; upper layers may lose root-cause fidelity.
- D-Bus async message bookkeeping (`nc->connect`) must stay consistent; code correctly clears/unrefs on both success and failure paths.

## Study Notes
- State machine centers on `nc->state` plus optional pending message pointer.
- Property updates are emitted immediately after connect/disconnect callbacks, so D-Bus clients should rely on property change signals rather than method return timing alone.
