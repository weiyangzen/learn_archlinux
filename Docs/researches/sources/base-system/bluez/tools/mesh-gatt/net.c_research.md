# Research: sources/base-system/bluez/tools/mesh-gatt/net.c

## Purpose
Implements mesh network transport engine: key store, beacon processing, address pool management, segmentation/reassembly (SAR), encryption/decryption, proxy filter setup, and outbound packet scheduling.

## Important Symbols / Config
- Global state: `struct mesh_net net` with IV/SEQ, proxy session, queues (`sar_in`, `msg_out`, `pkt_out`), and destination filter set.
- Key store structs and APIs implementing `keys.h` in this file.
- Beacon flow: `process_beacon`, `beacon_update`, IV update state machine.
- RX decode path: `net_data_ready` -> decode -> ctl/access dispatch.
- TX path: `net_access_layer_send` / `net_ctl_msg_send` -> `send_seg` -> `mesh_crypto_packet_encode` -> `mesh_gatt_write` queue.
- SAR timers: ack/message timeout handlers for inbound and outbound segments.

## Dependencies
- Tight coupling with `crypto.c`, `node.c`, `prov-db.c`, `gatt.c`, and shared utility macros.

## Integration Role
Core protocol runtime for all mesh data/control traffic.

## Risks
- Large mutable global state and manual queue/timer handling are error-prone.
- Several stubs/TODOs (`net_register_*`, control message coverage).
- Potential macro defects (e.g., `SET_PKT_ACK` macro form) require careful review before reuse.

## Study Notes
Start debugging from `net_data_ready` and `net_access_layer_send`; these define the dominant ingress/egress behavior.
