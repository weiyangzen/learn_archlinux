# Research: sources/base-system/bluez/monitor/ellisys.h

## Purpose
Declares Ellisys UDP injection control and packet forwarding APIs.

## Important Symbols / Config
- `ellisys_enable(server, port)`.
- `ellisys_inject_hci(tv, index, opcode, data, size)`.

## Dependencies
- Uses `struct timeval` and fixed-width integer types.

## Integration Role
- Imported by monitor control path to optionally duplicate traffic externally.

## Risks
- Interface does not expose state query or teardown API.

## Study Notes
- Minimal header reflects optional/sidecar integration behavior.
