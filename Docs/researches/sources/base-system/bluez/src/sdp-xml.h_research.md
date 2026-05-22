# Research: sources/base-system/bluez/src/sdp-xml.h

## Purpose
Declares SDP/XML conversion routines.

## Important symbols/config
- `convert_sdp_record_to_xml(...)`: stream-style emitter via callback appender.
- `sdp_xml_parse_record(...)`: parses XML into `sdp_record_t`.

## Dependencies
- Requires BlueZ SDP record types.

## Integration role
Thin interface consumed by profile registration paths and any record import/export helpers.

## Risks
- Caller must handle ownership and validation of generated/parsed records.

## Study notes
- The append-callback design avoids forcing one output container type (file, buffer, D-Bus payload, etc.).
