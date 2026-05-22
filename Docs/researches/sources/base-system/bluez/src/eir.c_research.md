# Research: `sources/base-system/bluez/src/eir.c`

## Purpose
`eir.c` parses and generates Extended Inquiry Response / advertising payload data used for Bluetooth device metadata exchange (names, UUIDs, tx power, class, appearance, manufacturer data, service data, OOB payloads).

## Important Symbols and Config
- Parsing/free entry points:
  - `eir_parse`, `eir_parse_oob`, `eir_data_free`.
- OOB generation:
  - `eir_create_oob`, internal `eir_generate_uuid128`.
- Data extraction helpers:
  - UUID parsers (`eir_parse_uuid16/32/128`), service data parsers, manufacturer parser.
- `eir_parse_data` stores unknown AD elements in `data_list` and marks RSI via `EIR_CSIP_RSI`.
- Lookup helper: `eir_get_service_data` by UUID string.
- Length constraints:
  - `EIR_OOB_MIN`, `EIR_SD_MAX_LEN`, `EIR_MSD_MAX_LEN`, `HCI_MAX_EIR_LENGTH` checks.

## Dependencies
- Bluetooth protocol definitions (`bluetooth.h`, `hci.h`, `sdp.h`).
- UUID conversion helpers (`uuid-helper.h`, `bt_uuid2string`).
- Shared helpers (`util_memdup`, LE byte accessors, queue utilities).
- GLib memory/string utilities.

## Integration Role
- Provides normalized parsed advertisement/EIR data that `device.c` imports into device properties (`UUIDs`, `ManufacturerData`, `ServiceData`, ad data).
- Supports secure/simple pairing OOB data flow by serializing/deserializing OOB blobs.

## Risks and Edge Cases
- Payload trust boundary: malformed lengths are handled defensively, but callers must still initialize `struct eir_data` correctly.
- Multiple name fields and trailing NUL/vendor quirks can overwrite prior parsed name.
- Truncation during OOB UUID emission changes AD type (`*_SOME` vs `*_ALL`), which consumers must interpret.
- Unknown AD types are retained; downstream code must handle them safely.

## Study Notes
- Parser is type-dispatch-centric; easiest path is follow `eir_parse` switch and map each type to output fields/lists.
- Memory ownership is mixed (`free` and `g_free`) by struct type; cleanup via `eir_data_free` is mandatory.
