# Research: `sources/base-system/bluez/monitor/lmp.c`

## Purpose
Decodes BR/EDR Link Manager Protocol packets (standard and escaped opcodes), printing field-level interpretation for pairing, encryption, feature negotiation, power control, AFH, and related procedures.

## Important symbols/config
- Opcode mapping and dispatch:
  - `struct lmp_data lmp_table[]`
  - `lmp_packet(const void *data, uint8_t size, bool padded)`
- Extended opcode handling:
  - uses escape path (`opcode == 127`) and `LMP_ESC4(...)`.
- Coverage helper:
  - `lmp_todo()` prints operations lacking dedicated decode function.
- Key decoders: `io_capability_*`, `features_*`, `version_*`, `set_afh`, `power_control_*`, `accepted(_ext)`, `not_accepted(_ext)`.

## Dependencies
- `bt.h` LMP structure layouts and constants.
- Shared packet/display helpers for features, errors, version/company output.

## Integration role
Called by packet monitor logic when HCI events carry LMP content (or equivalent monitor channel data), providing readable BR/EDR link negotiation diagnostics.

## Risks
- Many opcodes intentionally undecoded (table entries with no `func`), so analysis depth varies by command.
- Size checks depend on `padded`; wrong upstream padding metadata can produce false size errors.
- Text labels include minor inconsistencies (e.g., typo `LMP_name_res` vs common naming) but functional impact is low.

## Study notes
- `lmp_todo()` is useful for prioritizing future decoder implementation work.
- Fixed-size vs minimum-size semantics are explicitly encoded per opcode in table.

