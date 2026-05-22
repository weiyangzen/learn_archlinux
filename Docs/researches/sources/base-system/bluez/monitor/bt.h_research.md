# Research: sources/base-system/bluez/monitor/bt.h

## Purpose
Comprehensive Bluetooth protocol constants/structures header for monitor decoding. It provides packet layouts, opcodes, event IDs, and related structs for LL, LMP, HCI, L2CAP, ATT, SMP, and SDP parsing.

## Important Symbols / Config
- Transport packet kinds: `BT_H4_CMD_PKT`, `BT_H4_ACL_PKT`, `BT_H4_EVT_PKT`, `BT_H4_ISO_PKT`.
- Massive HCI command catalog (`BT_HCI_CMD_*`) and response/event structs.
- LE/ISO/BIS/CIS and newer feature definitions (PAST, BIG, CS, FSU, conn rate, codec capability commands, etc.).
- Error code constants (`BT_HCI_ERR_*`).
- L2CAP/ATT/SMP/SDP on-wire struct definitions.
- Utility macro `BT_HCI_CMD_BIT(_byte, _bit)` for command feature-bit indexing.

## Dependencies
- `stdint.h`; packed structs rely on compiler `__attribute__((packed))` support.
- Used widely by monitor decoders (`packet.c`, vendor modules, link-layer decoders).

## Integration Role
- Canonical type dictionary for all monitor protocol parsers.
- Enables decode modules to cast raw bytes into named protocol fields.
- Acts as synchronization point for spec evolution and vendor extensions.

## Risks
- Very large and manually maintained; drift from upstream Bluetooth spec is possible.
- Packed structs over raw wire bytes require strict length guards by callers to avoid OOB access.
- Subtle typos/macro mismatches in such a broad header can cascade into many decoders.

## Study Notes
- Coverage includes modern LE features (ISO, BIG/CIG/CIS, Channel Sounding telemetry commands/events), indicating monitor support for recent controller capabilities.
- Best treated as reference data; behavior is implemented in .c decoders.
