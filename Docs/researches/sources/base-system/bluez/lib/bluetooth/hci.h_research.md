# Research: sources/base-system/bluez/lib/bluetooth/hci.h

## Purpose
Primary HCI userspace ABI header for BlueZ: defines HCI constants, opcodes, packet/event formats, ioctl contracts, socket address/filter structures, and command/event payload structs for BR/EDR, AMP, and LE control paths.

## Important Symbols / Config
- Device/system constants: `HCI_MAX_DEV`, frame/event size limits, bus types (`HCI_USB`, `HCI_UART`, etc.), controller types (`HCI_PRIMARY`, `HCI_AMP`), device flags enum.
- Ioctl API: `HCIDEVUP`, `HCIGETDEVINFO`, `HCIINQUIRY`, and others for controller/connection management.
- HCI packet kinds and link packet bitmasks: `HCI_COMMAND_PKT`, `HCI_ACLDATA_PKT`, `HCI_ISODATA_PKT`, `ACL_PTYPE_MASK`, `SCO_PTYPE_MASK`.
- Error/status constants: extensive `HCI_*` error code list used across stack (`bt_error` mapping in `bluetooth.c` depends on these).
- OGF/OCF command definitions + packed CP/RP structs across:
  - Link Control / Link Policy / Host Controller / Info / Status / Testing / LE command groups.
- Event codes + packed event structs:
  - Classic events (`EVT_CONN_COMPLETE`, `EVT_CMD_COMPLETE`, etc.)
  - LE meta events and subevents (`EVT_LE_META_EVENT`, `EVT_LE_CONN_COMPLETE`, etc.)
  - AMP/physical/logical link events.
- Packet header structs: `hci_command_hdr`, `hci_event_hdr`, `hci_acl_hdr`, `hci_sco_hdr`, `hci_iso_hdr`.
- Utility macros: `cmd_opcode_pack/unpack`, ACL/ISO flag pack/unpack helpers.
- Socket-facing structures/options: `sockaddr_hci`, `hci_filter`, `HCI_CHANNEL_*`, `HCI_FILTER` option.
- Ioctl request structures: `hci_dev_info`, `hci_conn_info`, `hci_dev_list_req`, `hci_conn_list_req`, `hci_inquiry_req`.

## Dependencies
- Includes `stdint.h`, `sys/socket.h`, and `bluetooth/bluetooth.h`.
- Relies on packed layout semantics (`__attribute__((packed))`) for wire/kernel ABI compatibility.

## Integration Role
- Core contract consumed by `hci.c`, `hci_lib.h` users, BlueZ tools (`hciconfig`, scanners, etc.), and applications interacting with raw HCI sockets.
- Bridges userspace with kernel Bluetooth HCI implementation via ioctl and socket packet/event interfaces.

## Risks
- ABI strictness: any struct layout drift or incorrect packing breaks interoperability.
- Many variable-length payload patterns (`data[]`, flexible arrays) require careful external bounds management.
- Very broad compatibility surface (legacy + modern LE/AMP features), making safe modification difficult.
- Duplicate opcode aliasing exists for some semantics (e.g., power-level related reads) and can confuse maintainers.

## Study Notes
- `#ifndef __NO_HCI_DEFS` allows partial builds without full protocol macro/type set.
- Header is mostly declarative but effectively defines behavior contracts for all HCI request/response flows.
