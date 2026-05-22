# Research: `sources/base-system/bluez/monitor/l2cap.h`

## Purpose
Defines the monitor’s `l2cap_frame` abstraction plus inline parsing helpers and exported L2CAP processing APIs.

## Important symbols/config
- `struct l2cap_frame`: carries controller index, direction, handle, signaling identity, CID/PSM/channel/mode, data pointer and size.
- Inline utilities:
  - cloning/pull helpers (`l2cap_frame_clone*`, `l2cap_frame_pull`)
  - endian-specific readers/printers (`l2cap_frame_get_*`, `l2cap_frame_print_*`)
- Exports:
  - `l2cap_frame_init(...)`
  - `l2cap_frame(...)`
  - `l2cap_packet(...)`
  - `l2cap_dequeue_frame(...)`
  - `rfcomm_packet(...)` forward export.

## Dependencies
- Relies on global monitor formatting/util APIs (`print_text`, `print_field`, `get_leXX/get_beXX`) through including translation units.
- Uses `struct packet_conn_data` in dequeue prototype.

## Integration role
Shared contract used by multiple decoder modules (not only `l2cap.c`) to consume structured L2CAP payloads and perform safe progressive parsing.

## Risks
- Pointer arithmetic in inline helpers assumes valid frame provenance; misuse can underflow/overflow parsing in callers.
- Header exposes many inline parsing functions, coupling callers to low-level byte-order utilities.

## Study notes
- Most protocol decoders rely on `l2cap_frame_get_*` rather than direct casts; this is the intended safe pattern.

