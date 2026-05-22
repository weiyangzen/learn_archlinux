# Research: sources/base-system/bluez/src/storage.h

## Purpose
Declares legacy storage/config read helpers and SDP record conversion utilities.

## Important symbols/config
- Timeout/mode/name readers for adapter config.
- `record_from_string` and `find_record_in_list` utilities.

## Dependencies
- Exposes BlueZ address and SDP list/record types.

## Integration role
Interface layer used by modules that still consume textfile-based state.

## Risks
- API surface reflects historical storage format assumptions and may not align with newer config backends.

## Study notes
- Functions return negative errno-style values or null pointers depending on API style.
