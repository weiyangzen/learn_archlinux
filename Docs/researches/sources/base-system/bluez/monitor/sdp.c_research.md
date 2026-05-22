# Research: `sources/base-system/bluez/monitor/sdp.c`

## Purpose
Decodes Service Discovery Protocol PDUs over L2CAP, including nested SDP Data Element sequences and continuation-state reassembly across fragmented query responses.

## Important symbols/config
- Transaction/continuation tracking:
  - `struct tid_data tid_list[MAX_TID]`
  - `struct cont_data cont_list[MAX_CONT]`
  - `get_tid`, `store_continuation`, `handle_continuation`.
- Generic data element decoder:
  - `decode_data_elements(...)`
  - type/size tables (`type_table`, `size_table`).
- Attribute interpretation:
  - `attribute_table`, `print_attr*` helpers.
- PDU dispatch:
  - `sdp_table[]` and entrypoint `sdp_packet(const struct l2cap_frame *frame)`.

## Dependencies
- `l2cap.h` parsing helpers and monitor display/packet utilities.
- Bluetooth UUID translation helpers for UUID element rendering.

## Integration role
Invoked from `l2cap.c` for PSM 0x0001 to provide detailed SDP service search/attribute decode, including multi-packet continuation handling.

## Risks
- Continuation buffering has fixed slot counts (`MAX_TID`, `MAX_CONT`) and manual memory management; edge cases can drop state under high concurrency.
- Recursive data element decode depends on robust length fields; malformed captures can trigger frequent error fallbacks.
- Some primitive types (e.g., signed int printing) are minimally interpreted (hexdump only).

## Study notes
- This file is one of the deeper protocol parsers; understanding `get_bytes` and continuation matching logic is central.
- It intentionally balances strict validation with graceful hexdump fallback for unknown/invalid constructs.

