# Research: sources/base-system/bluez/tools/parser/ericsson.c

## Purpose
`ericsson.c` handles Ericsson-style vendor event framing and forwards embedded LMP content.

## Important symbols and config
- Entry point: `ericsson_dump`.
- Parses first vendor event byte (`event`) and applies a format-specific transformation for `event == 0x10`.
- Sets `frm->central` and `frm->handle`, patches one payload byte (`buf[5]` composition), advances buffer, then calls `lmp_dump`.

## Dependencies
- `parser.h` and `lmp_dump`.
- Routed from `hci.c` vendor event path for manufacturer IDs 0/37/48.

## Integration role
Acts as a vendor shim that normalizes Ericsson payload layout into generic LMP decoder expectations.

## Risks
- Performs in-place mutation of payload bytes; unexpected frame sizes can be dangerous if assumptions fail.
- Minimal bounds checking before indexing fixed offsets.

## Study notes
- If event is not `0x10`, it logs raw vendor event first, but still proceeds with handle/role extraction and `lmp_dump` flow.
