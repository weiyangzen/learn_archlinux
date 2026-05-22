# Research: `sources/base-system/bluez/doc/qualification/scpp-pics.rst`

## Purpose
Defines Scan Parameters Profile (ScPP/SCPP) ICS selections for qualification.

## Important symbols/config
- Version: `SCPP v1.0` selected.
- Role selection: Scan Client (`1_2`) selected; Scan Server (`1_1`) not selected.
- Transport: LE selected (`2_2`), BR/EDR excluded.
- Client features selected include:
  - service/characteristic discovery (`7_1..7_4`)
  - write Scan Interval Window (`8_1`)
  - notify Scan Refresh (`8_3`)
  - GATT client operations over LE (`9_1`, `9_3..9_8`, `9_10`)
  - GAP Central role (`10_1`)
- Optional CCC descriptor configuration path (`8_2`) is not selected.

## Dependencies
- LE GATT client capabilities and GAP central operation.
- Conditional requirements tie discovery feature alternatives together.

## Integration role
Narrow profile declaration targeting client-only ScPP behavior; informs which PTS cases are expected.

## Risks
- Client-only selection means server-side regressions would be out-of-scope for this qualification set.
- Notification behavior relies on robust GATT subscription handling.

## Study notes
- Useful for understanding why ScPP tests focus on discovery/write/notify rather than service hosting.
