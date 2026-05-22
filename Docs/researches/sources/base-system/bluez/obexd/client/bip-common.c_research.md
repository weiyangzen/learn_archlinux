# Research: sources/base-system/bluez/obexd/client/bip-common.c

## Purpose
Shared utility layer for BIP client logic: validates BIP-specific argument formats, parses image-properties XML into internal structures, and serializes parsed properties into D-Bus reply payloads.

## Important symbols/config
- Parsing/validation APIs:
  - `parse_pixel_range()` parses pixel geometry forms like `WxH`, `WxH-WxH`, and fixed-ratio `W**-WxH`.
  - `verify_encoding()` checks allowed image encodings via `encconv_table` (`JPEG`, `GIF`, `WBMP`, `PNG`, `JPEG2000`, `BMP`).
  - `parse_transform()` and internal `parse_transform_list()` validate transform tokens (`crop`, `stretch`, `fill`).
  - `parse_properties()` uses `GMarkupParser` (`properties_parser`) to parse `<image-properties>` XML.
  - `verify_properties()` enforces required fields for handle/native/variant/attachment entries.
  - `append_properties()` exports parsed object data as D-Bus `aa{sv}`.
- Constraints/constants:
  - `HANDLE_LEN=7`, `HANDLE_LIMIT=10000000`.
  - Static regex initialization for repeated validation (`regex_initialized` flags).
- Internal data model:
  - `struct prop_object` with `handle`, `name`, and GSLists of `native`, `variant`, `att` subrecords.

## Dependencies
- GLib: `GMarkup`, `GSList`, string helpers, allocation.
- D-Bus helpers: `g_dbus_dict_append_entry`, `DBusMessageIter`.
- OBEX stack headers for common types/logging (`gobex/gobex.h`, `obexd/src/log.h`).

## Integration role
Used by `bip.c` methods to parse remote image-properties payloads and validate user-provided image query options before constructing OBEX headers/body.

## Risks
- Multiple static regex objects without teardown (acceptable for daemon lifetime, but process-global state).
- Parsing is strict and rejects unknown attributes/elements; behavior changes in remote XML schemas can cause failures.
- `parse_unsignednumber()` returns `0` for invalid data and legitimate zero; callers interpret zero as invalid in several paths.

## Study notes
- `parse_iso8601_bip()` handles non-null-terminated strings and normalizes to `time_t` with local offset behavior.
- `parse_transform_list()` additionally enforces no duplicate transform classes.
