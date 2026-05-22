# Research: sources/base-system/bluez/doc/btmon-mgmt.rst

## Purpose
Explains BlueZ MGMT command/event flows visible in btmon, covering daemon handshake, adapter setup, discovery, pairing, connection lifecycle, advertising control, and status-code troubleshooting.

## Important symbols/config
- MGMT channel marker `@` and socket identifier (`{0xNNNN}`).
- Init handshake commands: Read Mgmt Version, Read Supported Commands, Read Controller List/Info.
- Common operations: Set Powered, Start/Stop Discovery, Pair Device, Add/Remove Advertising.
- Rich status catalog: Busy, Not Powered, RFKilled, Invalid Index, Permission Denied, etc.

## Dependencies
- Kernel MGMT protocol support and version compatibility.
- bluetoothd lifecycle and privileges (`CAP_NET_ADMIN`).
- Underlying HCI events for root-cause correlation.

## Integration role
Acts as the high-level control-plane complement to raw HCI analysis. It is key for understanding user-space intent and policy-driven behavior.

## Risks
- MGMT success can hide lower-layer instability unless HCI correlation is performed.
- Version mismatch between daemon and kernel can produce subtle unsupported feature behavior.
- Multiple clients on MGMT sockets complicate ownership of state changes.

## Study notes
- Strong command/event pattern catalog and grep-based analysis recipes.
- Recommends explicit MGMT-to-HCI correlation for non-specific failures (`Failed`, `Auth Failed`).
