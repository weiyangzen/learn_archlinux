# Research: sources/base-system/bluez/profiles/input/device.c

## Purpose
Implements BlueZ Classic HID profile device runtime (`org.bluez.Input1`) for BR/EDR input devices. It manages HIDP control/interrupt channels, SDP-derived HID metadata, UHID bridging, reconnect policy, and cleanup/disconnect flows.

## Important Symbols And Behavior
- `struct input_device`: per-service state (service/device refs, I/O channels, watches, reconnect/report timers, UHID handle, HID metadata flags).
- Global runtime knobs:
  - `idle_timeout` via `input_set_idle_timeout`.
  - `uhid_state` via `input_set_userspace_hid` (`disabled` / `enabled` / `persist`).
  - `classic_bonded_only` via `input_set_classic_bonded_only`.
- HID channel I/O:
  - `hidp_send_message`, `hidp_send_ctrl_message`, `hidp_send_intr_message`.
  - `hidp_recv_intr_data` forwards input reports to UHID.
  - `hidp_recv_ctrl_message` + subhandlers parse handshake/control/data on HIDP control channel.
- UHID bridge:
  - `uhid_connadd`, `uhid_disconnect`, `uhid_send_*_reply`, `hidp_send_get_report`, `hidp_send_set_report`, `hidp_send_output`.
  - Report request timeout via `REPORT_REQ_TIMEOUT` and `hidp_report_req_timeout`.
- SDP/HID parsing:
  - `extract_hid_record`, `extract_hid_desc_data`, `extract_hid_props`.
  - Reads HIDDescriptorList/flags and reconnection properties; applies `epox_endian_quirk` for known broken descriptors.
- Connection lifecycle:
  - `input_device_connect`/`input_device_disconnect`, `dev_connect`, `input_device_connected`, `connection_disconnect`.
  - Kernel HIDP fallback via `ioctl_connadd`/`ioctl_disconnect`/`ioctl_is_connected`.
  - Auto-reconnect scheduler (`input_device_enter_reconnect_mode`, `input_device_auto_reconnect`) up to 6 attempts every 30s.
- Server-side channel injection support for incoming sockets:
  - `input_device_exists`, `input_device_set_channel`, `input_device_close_channels`.

## Dependencies
- BlueZ core: adapter/device/profile/service/storage/sdp-client/dbus helpers.
- Bluetooth stack: HIDP ioctls, SDP attributes, BTIO L2CAP connections.
- GLib: `GIOChannel`, watches, key event loop primitives.
- UHID helper (`src/shared/uhid.h`) and timeout/queue utilities.

## Integration Role
This is the central Classic HID execution engine used by the `input` plugin. `manager.c` configures it; `server.c` feeds accepted incoming HIDP channels into it; it exposes `ReconnectMode` over D-Bus interface `org.bluez.Input1`.

## Risks
- Security posture depends on config (`ClassicBondedOnly`, security-level adjustments); misconfiguration can permit less-trusted input connections.
- Complex async state machine (dual channels + timers + watch callbacks) risks edge-case races around teardown/reconnect.
- UHID and kernel-HIDP mode branching increases behavior variance and testing surface.
- SDP descriptor parsing is brittle to malformed device data; errors fail connection setup.

## Study Notes
- Trace pairing/authorization path together with `server.c` to understand when unknown devices are rejected vs deferred.
- Reconnect policy is driven by SDP attributes (`HIDReconnectInitiate`, `HIDNormallyConnectable`) mapped to `ReconnectMode`.
- For report debugging, follow `report_req_pending`, `report_req_timer`, and `report_rsp_id` transitions.
