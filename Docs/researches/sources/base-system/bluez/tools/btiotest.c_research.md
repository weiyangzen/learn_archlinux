# Research: sources/base-system/bluez/tools/btiotest.c

## Purpose
General-purpose `btio` transport test utility for L2CAP, RFCOMM, SCO, and ISO connect/listen scenarios with configurable security, defer/accept/reject behavior, and disconnect timers.

## Important Symbols and Config
- Connection wrappers: `l2cap_connect/listen`, `rfcomm_connect/listen`, `sco_connect/listen`, `iso_connect/listen`.
- Shared session state: `struct io_data` with refcount and timers.
- CLI via GLib options for channel/psm/cid/address type/security/priority/role/defer/reject/disconnect.
- ISO defaults: `struct bt_iso_qos qos` with preset CIG/CIS stream parameters.

## Dependencies
- GLib main loop and `btio` convenience APIs.
- BlueZ and kernel Bluetooth socket stack.

## Integration Role
- Protocol-agnostic transport exerciser for acceptance timing, security transitions, and teardown behavior.

## Risks
- Uses many optional combinations; unsupported tuples can fail late.
- Security update (`-U`) during active connection may produce stack-specific outcomes.
- Default behaviors (auto accept timing) can surprise when scripting.

## Study Notes
- Deferred setup mode routes through explicit confirmation callback path.
- Prints negotiated metadata (MTU, key size, class, handle) on connect.
