# Research: sources/base-system/bluez/gobex/gobex-header.c

## Purpose
Implements OBEX header object model and codec: typed header creation, decode/encode, conversion helpers (Unicode/bytes/integers), and varargs header-list construction.

## Important symbols/config
- Internal encoding classes inferred from ID high bits:
  - `G_OBEX_HDR_ENC_UNICODE`, `BYTES`, `UINT8`, `UINT32`.
- `struct _GObexHeader`:
  - `id`, `extdata`, value length (`vlen`), full encoded length (`hlen`), union payload.
- Encoding/decoding:
  - `g_obex_header_encode()`, `g_obex_header_decode()`.
  - Uses network byte order for numeric fields.
- Unicode conversion:
  - `utf8_to_utf16()` and `utf16_to_utf8()` handle OBEX big-endian UTF-16 requirement.
- Builders/getters:
  - `new_unicode/new_bytes/new_uint8/new_uint32/new_tag/new_apparam`.
  - `get_unicode/get_bytes/get_uint8/get_uint32/get_apparam`.
- Utilities:
  - `g_obex_header_get_id()`, `g_obex_header_get_length()`.
  - `g_obex_header_create_list()` builds `GSList` from varargs `(id, value..., next_id...)`.

## Dependencies
- GLib conversion/allocation/error APIs.
- `src/shared/util.h` (`util_memdup`).
- `gobex-apparam` for application parameter tag wrapping.
- Debug helpers from `gobex-debug.h`.

## Integration role
- Sits between packet framing (`gobex-packet.c`) and high-level request builders (`gobex.c`, `gobex-transfer.c`).
- Encapsulates wire-format details so upper layers can work with typed values.

## Risks
- `g_obex_header_new_tag()` uses fixed stack buffer (`1024`) for encoded app params; oversized parameter sets fail.
- `g_obex_header_create_list()` assumes vararg types exactly match header encoding class; mismatches can crash or corrupt packet composition.
- Decode with `G_OBEX_DATA_REF` returns pointers into caller-owned packet memory; lifetime coupling is strict.

## Study notes
- Parsing path is defensive with explicit length checks and meaningful `GError` messages.
- Header IDs are not validated against semantic meaning beyond type bits; protocol correctness is delegated to callers.
