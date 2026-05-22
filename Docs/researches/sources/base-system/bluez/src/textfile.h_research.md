# Research: sources/base-system/bluez/src/textfile.h

## Purpose
Declares file/path helpers and key/value text storage API.

## Important symbols/config
- `create_filename`, `create_file`, `create_name` path creation utilities.
- CRUD APIs: `textfile_put`, `textfile_get`, `textfile_del`.
- Iteration API: `textfile_foreach` with `textfile_cb` callback.

## Dependencies
- Uses `mode_t` and standard C string parameters.

## Integration role
Shared header for modules reading/writing BlueZ text-based state files.

## Risks
- Caller must free returned string from `textfile_get`.

## Study notes
- `create_filename` is `printf`-annotated for format-string checking.
