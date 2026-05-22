# Research: `sources/base-system/bluez/monitor/packet.h`

## Purpose
Primary monitor packet-layer interface header: filter flags, shared connection/latency structs, and declarations for packet ingestion, formatting, and protocol dispatch helpers.

## Important symbols/config
- Filter mask definitions: `PACKET_FILTER_SHOW_*`.
- Metrics/data structs:
  - `struct packet_latency`
  - `struct packet_frame`
  - `struct packet_conn_data` (connection metadata, queues, custom data hooks).
- Core APIs:
  - filter control (`packet_set_filter`, `packet_add_filter`, ...)
  - formatting helpers (`packet_hexdump`, `packet_print_*`)
  - ingress dispatch (`packet_hci_*`, `packet_control`, `packet_monitor`, `packet_simulator`)
  - index lifecycle logging (`packet_new_index`, `packet_del_index`, ...)
  - TODO utility (`packet_todo`).

## Dependencies
- Uses `timeval`, `ucred`, socket-related types.
- References `struct queue` in `packet_conn_data` (provided by shared queue module in implementation).

## Integration role
Acts as the central API contract connecting monitor front-end capture readers/control sockets with all protocol-specific decoders and display routines.

## Risks
- Broad surface area increases coupling; changes can ripple across many modules.
- `packet_conn_data` contains multiple raw pointers/callbacks; ownership discipline is critical in implementations.

## Study notes
- Understanding this header is key to navigating monitor architecture; many source files depend on its declarations for both parsing and output formatting.

