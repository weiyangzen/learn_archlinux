# Research: sources/base-system/bluez/doc/hci-protocol.rst

## Purpose
Describes Linux Bluetooth HCI socket programming model: address struct, channels, and key socket options.

## Important symbols/config
- Socket creation: `socket(PF_BLUETOOTH, SOCK_RAW, BTPROTO_HCI)`.
- `sockaddr_hci` with `hci_dev` and `hci_channel`.
- Channels: `RAW`, `USER`, `MONITOR`, `CONTROL`, `LOGGING`.
- `HCI_FILTER` struct for raw-event filtering (`type_mask`, `event_mask[]`, `opcode`).
- Buffer controls (documented as `BT_SNDBUF/BT_RCVBUF` with examples referencing `BT_SNDMTU/BT_RCVMTU`).

## Dependencies
- Kernel AF_BLUETOOTH HCI implementation.
- `<bluetooth/hci.h>` API definitions.

## Integration role
Developer-facing API reference for low-level adapter control/monitor applications.

## Risks
- Terminology inconsistency in option names vs example constants can confuse implementers.
- Channel misuse (`USER` disables kernel processing) can break normal stack behavior if misunderstood.

## Study notes
- Compact but essential for writing custom control/monitor clients.
- Good reminder that monitor/control/logging channels require specific buffer option scope.
