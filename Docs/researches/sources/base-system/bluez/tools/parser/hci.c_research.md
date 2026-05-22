# Research: sources/base-system/bluez/tools/parser/hci.c

## Purpose
`hci.c` is the core BlueZ parser for HCI traffic: commands, events, ACL/SCO data, and vendor packets, with broad classic + LE coverage.

## Important symbols and config
- Large string tables for event names, LE subevents, command groups (`cmd_*_str`), and error code text.
- Global manufacturer state: `static uint16_t manufacturer`; updated from `Read Local Version` command-complete response.
- Major entry points/helpers:
- `hci_dump` top-level packet-type dispatcher.
- `command_dump`, `event_dump`, `acl_dump`, `sco_dump`, `vendor_dump`.
- Hundreds of command/event-specific decode helpers for OGF/OCF and event payloads.
- LE-specific decoders include advertising reports, connection complete/update, feature reads, and parameter dumpers.
- Security/privacy-sensitive output redaction relies on `parser.flags & DUMP_NOVENDOR` for keys/PIN/vendor traffic.

## Dependencies
- `parser.h`, `bluetooth/hci.h`, `bluetooth/hci_lib.h`.
- Delegates to many subparsers: `l2cap_dump`, `csr_dump`, `ericsson_dump`, `bpa_dump`.
- Uses `l2cap_clear` on disconnection event to clear per-handle channel state.

## Integration role
This file is the parser backbone for Bluetooth trace decoding. It determines protocol routing depth, verbosity behavior, vendor handling, and cross-layer state propagation.

## Risks
- Heavy reliance on packed-struct casting and expected packet lengths; malformed capture data can misparse fields.
- Stateful manufacturer switching can alter vendor decode path mid-stream.
- High maintenance surface: many hard-coded opcode/event mappings and legacy assumptions.
- ACL/SCO handling includes side effects (audio write, reassembly forwarding) that couple parsing with output/IO.

## Study notes
- Verbose mode gates most semantic decode; non-verbose falls back to raw dumps quickly.
- Vendor behavior is manufacturer-specific: Ericsson and CSR have dedicated decode hooks; manufacturer 12 routes to BPA.
- `event_dump` also performs important housekeeping (manufacturer update and L2CAP handle cleanup).
