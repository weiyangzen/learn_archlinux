# Research: sources/base-system/bluez/src/storage.c

## Purpose
Legacy helper utilities for reading text-backed adapter settings and converting SDP record string forms.

## Important symbols/config
- Text setting readers: `read_discoverable_timeout`, `read_pairable_timeout`, `read_on_mode`, `read_local_name`.
- SDP conversion: `record_from_string` (hex string -> SDP PDU -> `sdp_record_t`).
- Record lookup utility: `find_record_in_list` by service class UUID string.

## Dependencies
- `textfile.c` storage helpers.
- SDP libs and `uuid-helper` conversion.

## Integration role
Provides lightweight compatibility support for persistent config retrieval and SDP record matching utilities.

## Risks
- Input parsing is simplistic; invalid text records often map to `-ENOENT` or null returns without rich diagnostics.
- `read_local_name` path creation differs from `create_name` pattern (direct `/%s/config` formatting).

## Study notes
- `GLOBAL_TRUST` and `struct match` exist but are unused in this file segment, hinting at historical/trimmed functionality.
