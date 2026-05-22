# Research: sources/base-system/bluez/lib/bluetooth/mgmt.h

## Purpose
Comprehensive ABI header for BlueZ management channel (kernel controller management opcodes, events, statuses, and payload structs).

## Important Symbols and Config
- Core framing: `struct mgmt_hdr`, `MGMT_HDR_SIZE`, `struct mgmt_tlv`, `struct mgmt_addr_info`.
- Status codes: `MGMT_STATUS_*`.
- Controller setting bits: `MGMT_SETTING_*` (powered, LE, advertising, privacy, ISO roles, PAST, etc.).
- Operation IDs: `MGMT_OP_*` from version/index reads through extended advertising, monitor, mesh, and `HCI_CMD_SYNC`.
- Event IDs: `MGMT_EV_*` for command completion/status, device lifecycle, discovery, adv monitor, mesh, resume/suspend, BIG/PA sync event labels.
- Bitfields for advertising/PHY/device flags: `MGMT_ADV_FLAG_*`, `MGMT_PHY_*`, `DEVICE_FLAG_*`.
- Human-readable lookup tables and helpers: `mgmt_op[]`, `mgmt_ev[]`, `mgmt_status[]`, plus `mgmt_opstr`, `mgmt_evstr`, `mgmt_errstr`.

## Dependencies
- Uses BlueZ `bdaddr_t` and packed struct conventions.
- Closely synchronized with Linux kernel Bluetooth mgmt interface.

## Integration Role
- Primary control plane between `bluetoothd`/tools and kernel bluetooth subsystem.
- Defines payloads for provisioning keys, pairing flows, privacy, extended advertising, monitors, mesh, experimental features.

## Risks
- Very large evolving ABI: version skew with kernel can break operations/events.
- Extensive variable-length structures (`[]` / `[0]`) require strict bounds checks.
- Opcode/event tables must track numeric IDs; mismatch causes wrong diagnostics.

## Study Notes
- Best read as protocol catalog: framing, commands, replies, events, then helper mappings.
- Important anchor for auditing capability negotiation and feature enablement paths.
