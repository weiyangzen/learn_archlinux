# Research: sources/base-system/bluez/emulator/b1ee.c

## Purpose
`b1ee` is a BlueZ emulator utility that bridges local `/dev/vhci` HCI traffic to a remote TCP server and optional sniffer channel (`0xb1ee`/`0xb1ef` default ports). It enables remote Bluetooth controller testing over IP while keeping a local virtual HCI endpoint.

## Important Symbols and Flow
- `main()`: parses `--port` / `--sniffer-port`, connects to remote endpoints, enables sniffer, opens `/dev/vhci`, wires event loop handlers.
- `set_port()`: validates numeric port string (`0..65535`) before use.
- `do_connect()`: resolves host via `getaddrinfo`, tries sockets iteratively.
- `server_read_callback()`: reassembles HCI event packets from stream framing and writes complete packets into `/dev/vhci`.
- `vhci_read_callback()`: forwards local H4 bytes from `/dev/vhci` back to remote server socket.
- `sniffer_read_callback()`: drains sniffer data and logs size-only telemetry.
- `mainloop_*` integration (`src/shared/mainloop.h`) drives asynchronous socket/fd processing and signal-triggered shutdown.

## Dependencies
- BlueZ headers: `bluetooth/bluetooth.h`, `bluetooth/hci.h`.
- BlueZ shared mainloop (`mainloop_init`, `mainloop_add_fd`, `mainloop_run_with_signal`).
- Linux virtual HCI device `/dev/vhci`.
- POSIX networking and fd APIs (`socket/connect/recv/write/open`).

## Integration Role
- Acts as a thin transport adapter between a remote emulator server and local HCI stack consumers.
- Useful in distributed test setups where controller emulation and host stack run on different machines.
- Complements `btdev`/emulator server components by exposing their HCI stream to kernel-space virtual controller plumbing.

## Risks and Edge Cases
- `do_connect()` uses `res->ai_addr` in `connect()` while iterating `info`; this can connect using the wrong addrinfo record.
- Stream packet parsing in `server_read_callback()` assumes only `HCI_EVENT_PKT`; other packet types from server cause hard failure.
- Partial-read buffering logic is fragile and can desynchronize if malformed packet length is received.
- Minimal error recovery: most read/write failures only log and continue.
- Requires privileged access to `/dev/vhci`.

## Study Notes
- Packet assembly keeps state in `server_pkt_*` globals; this is single-stream and non-reentrant by design.
- Sniffer enable command is static 8-byte payload sent once after sniffer connect.
- Tool is intentionally narrow: no protocol-level interpretation beyond event-header length extraction.
