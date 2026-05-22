# Research: sources/base-system/bluez/profiles/input/server.c

## Purpose
Implements Classic HID listening server for incoming HIDP connections, authorization checks, and channel handoff into `device.c`.

## Important Symbols And Behavior
- `struct input_server`: per-adapter listener state (`ctrl`, `intr`, pending `confirm`).
- Connection path:
  - `server_start` opens listeners on HIDP CTRL/INTR PSM with computed security level.
  - `connect_event_cb` handles accepted sockets and calls `input_device_set_channel`.
  - Unknown device CTRL connections may receive virtual-cable-unplug byte `0x15` before close.
- Authorization path on interrupt channel:
  - `confirm_event_cb` requests authorization (`btd_request_authorization`).
  - `auth_callback` accepts/rejects pending connection and coordinates channel cleanup.
- Sixaxis/DS4 compatibility:
  - `dev_is_sixaxis` checks VID/PID against `sixaxis.h` table.
  - `sixaxis_browse_sdp` + callback defer channel integration until service discovery completes.
- Security tuning:
  - `get_necessary_sec_level` uses cable-pairing state + `input_get_classic_bonded_only`.
  - `server_set_cable_pairing` live-updates listen socket security level.

## Dependencies
- BTIO listen/accept, GLib I/O channels, D-Bus authorization, BlueZ adapter/device/profile APIs.
- Local modules: `device.h`, `sixaxis.h`.

## Integration Role
Acts as ingress gateway for remote-initiated Classic HID connections and policy enforcement before device runtime binds channels.

## Risks
- Split CTRL/INTR authorization sequencing is stateful; race/misorder bugs can strand channels.
- Unknown-device handling sends protocol bytes directly; behavior depends on peer expectations.
- Sixaxis exceptions add compatibility complexity and divergent path from normal HID devices.

## Study Notes
- To debug rejected inbound connections, inspect return codes from `input_device_set_channel` and authorization result path.
- Security behavior is jointly controlled here and later in `device.c` connection setup.
