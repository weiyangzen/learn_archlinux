# Research: sources/base-system/bluez/lib/bluetooth/hci_lib.h

## Purpose
Public helper API for BlueZ HCI user-space control. It exposes convenience wrappers for opening HCI devices, sending commands/requests, querying controller/remote properties, and string/bitmask conversion helpers.

## Important Symbols and Config
- Core structs: `struct hci_request`, `struct hci_version`.
- Device/session APIs: `hci_open_dev`, `hci_close_dev`, `hci_send_cmd`, `hci_send_req`.
- BR/EDR control APIs: inquiry, connection/disconnect, class/name/features/policy/RSSI/AFH/clock accessors.
- LE control APIs: scan/advertising enable, create/update LE connection, white/resolving list operations.
- Utility conversion APIs: `hci_*tostr`, `hci_strto*`, command/features pretty-printers.
- Inline bit helpers and HCI filter helpers: `hci_set_bit`, `hci_filter_set_event`, `hci_filter_set_opcode`, etc.

## Dependencies
- Includes `bluetooth/bluetooth.h` and `bluetooth/hci.h` for address/types and packet constants.
- Designed to be implemented by BlueZ lib sources (not in this header).

## Integration Role
- Primary consumer-facing API for classic and LE HCI interactions used by BlueZ tools/daemons and external applications.
- Sits above raw socket ioctl/send framing and below profile/service layers.

## Risks
- Many APIs take raw pointers and lengths; caller mistakes can corrupt request/response parsing.
- Bit helper casts to `uint32_t *` and assumes suitable alignment/size in caller-provided masks.
- Large API surface across legacy and modern HCI features; partial controller support can cause runtime errors.

## Study Notes
- Grouped by behavior: device lifecycle, remote/local info, policy/power metrics, LE procedures, text conversion.
- Filter inline helpers are central for event-driven HCI socket readers.
