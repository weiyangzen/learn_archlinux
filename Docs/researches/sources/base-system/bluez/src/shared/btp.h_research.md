# Research: `sources/base-system/bluez/src/shared/btp.h`

## Purpose
Defines Bluetooth Tester Protocol (BTP) wire structures, service/opcode/event constants, and the public transport API consumed by `btp.c` users.

## Important Symbols and Config
- Generic framing:
  - `struct btp_hdr` with `service/opcode/index/data_len` and variable payload.
  - `BTP_INDEX_NON_CONTROLLER`, `BTP_ERROR_*` codes.
- Service IDs: `BTP_CORE_SERVICE`, `BTP_GAP_SERVICE`, `BTP_GATT_SERVICE`, `BTP_L2CAP_SERVICE`, `BTP_MESH_NODE_SERVICE`, `BTP_BAP_SERVICE`.
- Extensive packed command/response/event structs for:
  - CORE register/unregister and readiness.
  - GAP settings, discovery, connect/pair/auth events.
  - GATT discovery/read/write operations.
  - BAP discovery command and event.
- Public API:
  - `btp_new()/btp_cleanup()`.
  - `btp_set_disconnect_handler()`.
  - `btp_send()/btp_send_error()`.
  - Handler registration/unregistration functions.

## Dependencies
- Requires `stdbool.h` and Bluetooth address types.
- Uses packed attribute macro (`__packed`) for strict wire layout.

## Integration Role
- Primary protocol contract used by test harnesses and tooling to drive BlueZ behavior via service-specific commands/events.
- Gives strong compile-time documentation of wire formats for each supported service.

## Risks and Edge Cases
- Many flexible-array payload structs; caller must validate lengths rigorously.
- Endianness conversion is caller responsibility for multi-byte fields.
- Protocol evolution requires synchronized updates across service constants, structs, and handler logic.

## Study Notes
- Use this header as authoritative opcode/event reference during test automation work.
- Pair each struct/op with service implementation to confirm exact payload ordering and allowed states.
