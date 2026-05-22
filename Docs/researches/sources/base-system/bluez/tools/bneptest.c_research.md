# Research: sources/base-system/bluez/tools/bneptest.c

## Purpose
Interactive BNEP client/server test utility supporting setup negotiation, control frame injection, and generic/compressed frame transmission.

## Important Symbols and Config
- Modes: `MODE_LISTEN`, `MODE_CONNECT`.
- Frame builders: `send_ctrl_frame`, `send_general_frame`, `send_compressed_frame`.
- Session path: `bnep_init()`, `bnep_new()`, `bnep_connect()`, `bnep_server_add()`.
- Infra knobs: bridge/interface names, protocol/mcast ranges, retransmission counters, timeout, no-close mode.

## Dependencies
- BlueZ BNEP profile helpers (`profiles/network/bnep.h`) and `btio` transport.
- Linux bridge ioctls (`SIOCBRADDBR`, `SIOCBRDELBR`, forward-delay control).

## Integration Role
- Manual and fault-injection tool for PAN/BNEP interop and control-message behavior.

## Risks
- Creates/deletes bridge interfaces; can disturb host network state.
- Accepts many unchecked numeric/text inputs that directly shape wire frames.
- Blocking sleeps for send timeout can stall interaction.

## Study Notes
- `setup_bnep_cb` peeks initial setup packet and installs server endpoint.
- Supports both BNEP control and data retransmission loops.
- Cleanup path tears down BNEP and server interface binding.
