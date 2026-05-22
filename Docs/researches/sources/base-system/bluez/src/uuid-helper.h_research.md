# Research: sources/base-system/bluez/src/uuid-helper.h

## Purpose
Declares UUID and modalias helper conversion APIs.

## Important symbols/config
- `bt_modalias`, `bt_uuid2string`, `bt_name2string`, `bt_string2uuid`.

## Dependencies
- Uses BlueZ UUID types.

## Integration role
Utility header consumed across profile/storage/SDP modules.

## Risks
- String-returning helpers allocate memory; callers must free.

## Study notes
- `bt_name2string` is useful normalization entry point when accepting user/profile-provided UUID identifiers.
