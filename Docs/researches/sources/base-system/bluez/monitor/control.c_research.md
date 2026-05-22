# Research: sources/base-system/bluez/monitor/control.c

## Purpose
Primary monitor I/O orchestrator. It opens control/monitor channels, decodes management events, reads btsnoop files, handles UNIX monitor server clients, TTY/RTT sources, and optional kernel message ingestion.

## Important Symbols / Config
- Global state:
- `btsnoop_file`, `hcidump_fallback`, `decode_control`, `filter_index`.
- `struct control_data` with channel, fd, input buffer, partial offset.
- Event decode entry: `control_message(opcode, data, size)` with extensive MGMT event switch.
- I/O callbacks: `data_callback`, `client_callback`, `tty_callback`, `kmsg_callback`, `rtt_callback`.
- Setup APIs: `control_writer`, `control_reader`, `control_server`, `control_tty`, `control_rtt`, `control_tracing`.
- BPF index filter via `attach_index_filter()`.

## Dependencies
- BlueZ shared libs: `btsnoop`, `mainloop`, util helpers.
- Monitor subsystems: `packet`, `display`, `ellisys`, `hcidump`, `jlink`, `tty`.
- Linux sockets/filtering (`AF_BLUETOOTH`, `SO_ATTACH_FILTER`, UNIX socket server).

## Integration Role
- Central runtime plumbing between packet sources and protocol decoders.
- Feeds decoded or raw packets into `packet_monitor()` and optional Ellisys injection/btsnoop capture.
- Provides compatibility path (`hcidump_tracing`) when monitor channel binding fails.

## Risks
- High complexity and many input sources increase state/edge-case surface.
- TTY frame parsing depends on strict framing; corrupted streams are partially recovered but may desync.
- `decode_control` toggle can suppress management visibility unexpectedly if misconfigured.

## Study Notes
- `control_reader()` supports multiple btsnoop formats and applies display filters dynamically.
- Index-level filtering is enforced in-kernel with BPF for efficient narrowing.
