# Research: sources/base-system/bluez/emulator/bthost.c

## Purpose
Core emulated Bluetooth host stack endpoint for BlueZ emulator tests. It serializes outgoing HCI/L2CAP/RFCOMM/SCO/ISO traffic, parses incoming H4 packets/events, and drives connection/security control flows.

## Important Symbols / Config
- `struct bthost`, `struct btconn`, `struct l2conn`, `struct rcconn`: primary runtime state.
- HCI command queueing: `send_command`, `queue_command`, `next_cmd` gated by controller `ncmd` credits.
- Packet assembly/fragmentation: `send_iov` (ACL MTU), `send_iso` (ISO MTU and PB/TS flag handling).
- Event pipeline: `process_evt` with handlers for classic, LE meta, SCO, ISO lifecycle.
- L2CAP handlers: BR/EDR signaling (`l2cap_sig`), LE signaling (`l2cap_le_sig`), LE credit/ecred flow control.
- RFCOMM engine: SABM/UA/DM/UIH/MCC PN/MSC handling and channel hooks.
- Security integration: SMP hooks via `smp_*` APIs; SC toggles via `bthost_set_sc_support`.
- Extended LE/ISO helpers: ext adv, PA/PAST, BIG/BIS, CIG/CIS helper command wrappers.

## Dependencies
- BlueZ monitor/shared headers: `monitor/bt.h`, `monitor/rfcomm.h`, `src/shared/{util,queue,ad,tester}.h`.
- SMP subsystem via `bthost.h`-declared `smp_*` functions.
- Linux/Bluetooth wire structs from `bluetooth/*` headers.

## Integration Role
- Used by `hciemu.c` as host-side peer for emulated controllers (`btdev`) through socketpair bridging.
- Provides high-level test hooks (CID/SCO/ISO/RFCOMM callbacks) for emulator-based test scenarios.
- Acts as protocol glue between VHCI/btdev transport and test logic.

## Risks
- Very stateful; incorrect ordering of events/fragments can leave partial buffers (`recv_data`) and protocol desync.
- Many manual memory lifecycles for nested linked structures; regression risk in disconnect/cleanup paths.
- RFCOMM and L2CAP ecred branches include TODO/fallback behavior; edge-case interoperability may be incomplete.
- Command/event coverage includes explicit "Unhandled" branches; new opcodes can silently degrade behavior.

## Study Notes
- Command wrappers near file tail are useful API surface; internals above mid-file are protocol state machines.
- LE and BR/EDR signaling are split by CID (`0x0001`/`0x0005`) and SMP CIDs (`0x0006`/`0x0007`).
- Best read order: transport framing (`bthost_receive_h4`) -> event handlers -> L2CAP handlers -> RFCOMM helpers.
