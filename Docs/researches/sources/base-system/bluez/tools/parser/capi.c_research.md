# Research: sources/base-system/bluez/tools/parser/capi.c

## Purpose
`capi.c` decodes CAPI 2.0 style control/data messages (including interoperability/facility/manufacturer branches), often used with CMTP transport.

## Important symbols and config
- Command/subcommand mappers: `cmd2str`, `subcmd2str`.
- Rich status/selector dictionaries: `info2str`, `interopsel2str`, `facilitysel2str`, `func2str`.
- Common parser core: `cmd_common` extracts controller/PLCI/NCCI and confirmation info.
- Per-command handlers: `cmd_alert`, `cmd_connect`, `cmd_info`, `cmd_interoperability`, `cmd_data_b3`, `cmd_manufacturer`, etc.
- Entry point: `capi_dump` parses common CAPI header and dispatches by command.

## Dependencies
- `parser.h` for byte extraction and dump helpers.
- Called by `cmtp.c` after segment reassembly.

## Integration role
Acts as the semantic decode layer for telephony/control-plane frames tunneled via Bluetooth CMTP.

## Risks
- Many branches manually advance `frm->ptr/len`; malformed lengths can desynchronize parsing.
- Some variable-length fields are only hex-dumped, so full semantics are partial.

## Study notes
- Interoperability selector `0x0001` has the deepest decode logic (register/version/manufacturer/serial retrieval paths).
- Manufacturer handling recognizes printable 4-byte IDs and has a specific `AVM!` branch.
