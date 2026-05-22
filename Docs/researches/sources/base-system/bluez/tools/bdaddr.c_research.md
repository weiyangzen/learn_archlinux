# Research: sources/base-system/bluez/tools/bdaddr.c

## Purpose
`bdaddr` reads and optionally changes controller BD_ADDR using vendor-specific HCI commands by manufacturer ID.

## Important Symbols and Config
- Vendor command handlers: Ericsson, CSR, TI, Broadcom, Zeevo, Marvell, ST.
- Dispatch table: `vendor[]` maps `manufacturer compid -> write/reset callbacks`.
- Flags: `-r` reset after write, `-t` transient CSR behavior.

## Dependencies
- BlueZ HCI API (`hci_send_req`, `hci_read_local_version`, `hci_devinfo`).
- OUI helper `src/oui.h` for company name lookup.

## Integration Role
- Maintenance utility for adapter identity programming in factory/lab workflows.

## Risks
- Writes permanent identity data; misuse can brick connectivity or violate policy.
- Manufacturer matching controls code path; unsupported vendors are hard-fail.
- Some paths use opaque vendor payload formats with minimal response verification.

## Study Notes
- Reads current address first and prints old/new with company text if resolvable.
- CSR path crafts raw vendor payload and checks response opcode/status bytes.
